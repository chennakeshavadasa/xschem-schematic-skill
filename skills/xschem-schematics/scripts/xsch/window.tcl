# Two tools in the window of xschem, read by the project's xschemrc. Written by "xsch.py init"; nothing in it belongs to one machine.
#
#   Check and save   button in the tool bar and in the menu "Sheet": looks at the open sheet (connections, names), asks who did what, saves it, writes a line with the time into the history of the sheet (the box under
#                    its title and history/NAME.txt), and shows what the check of the rules says about it
#   Values           Ctrl and a click on "values" beside a plot, or in the menu "Sheet": the curves of the plot in a window of their own. The mouse reads every curve; a click sets the mark A, a right click the mark B;
#                    drag to zoom, turn the wheel, double click for the whole. "My last run" shows the result of your own simulation of this bench: also a file of 1 GB opens in seconds, because only the signals that are
#                    asked for are read and each piece of the time axis keeps its lowest and its highest value
#
# Nothing here changes a circuit. The program xsch.py is found through simulations/.tool, which every "xsch.py draw" writes, or through the environment variable XSCH.

namespace eval xsch {
  variable here [file dirname [file normalize [info script]]]
  variable colours {#4fc3f7 #ffb74d #f06292 #aed581 #ba68c8 #fff176 #4db6ac #ff8a65 #90a4ae #e57373 #7986cb #dce775}
  variable count 0
  variable W
}

# ---- Check and save ----------------------------------------------------------------------------------------------------------------------------------------------------------
proc xsch::author_file {} {return [file join $::env(HOME) .xschem xsch_author]}

proc xsch::author {} {
  if {![catch {open [author_file]} f]} {set a [string trim [read $f]]; close $f; if {$a ne {}} {return $a}}
  if {[info exists ::env(USER)]} {return $::env(USER)}
  return {}
}

# runs xsch.py for this project and returns what it says; an error when it is not found or fails
proc xsch::tool {args} {
  variable here
  set p {}
  if {[info exists ::env(XSCH)]} {set p $::env(XSCH)} elseif {![catch {open [file join $here simulations .tool]} f]} {set p [string trim [read $f]]; close $f}
  if {$p eq {} || ![file exists $p]} {error "The program xsch.py was not found. Run \"xsch.py draw\" once in this project, or set the environment variable XSCH to its path."}
  return [exec python3 $p --project $here {*}$args 2>@1]
}

# what is wrong with the open sheet: the messages of xschem's own netlist run that say something, one a line
proc xsch::faults {} {
  set sch [xschem get schname]
  set old $::top_is_subckt
  set ::top_is_subckt [expr {![string match {*/BENCHES/*} $sch]}]
  set out {}
  if {[catch {xschem netlist -messages -noalert -nohier xsch_check.spice} msg]} {lappend out $msg}
  set ::top_is_subckt $old
  catch {file delete [file join $::netlist_dir xsch_check.spice]}
  foreach ln [split $msg \n] {
    if {[regexp -nocase {rror|not found|undefined|unconnected|undriven|shorted|duplicat} $ln] && ![regexp {^\s*$} $ln]} {lappend out [string trim $ln]}
  }
  return [lsort -unique $out]
}

proc xsch::check_and_save {} {
  set sch [xschem get schname]
  set name [file rootname [file tail $sch]]
  set bad [faults]
  set t .xschsave
  catch {destroy $t}
  toplevel $t
  wm title $t "Check and save: $name"
  set n [llength $bad]
  label $t.r -anchor w -justify left -text [expr {$n ? "$n thing[expr {$n > 1 ? {s} : {}}] found in the check:" : "The check found nothing wrong."}] -fg [expr {$n ? {#c62828} : {#2e7d32}}] -font {-weight bold}
  grid $t.r -columnspan 2 -sticky ew -padx 10 -pady {10 2}
  if {$n} {
    text $t.b -height [expr {min(8, $n)}] -width 90 -wrap word
    $t.b insert end [join $bad \n]
    $t.b configure -state disabled
    grid $t.b -columnspan 2 -sticky ew -padx 10
  }
  label $t.l1 -text "Who"
  entry $t.who -width 40
  $t.who insert 0 [author]
  label $t.l2 -text "What was done"
  text $t.what -height 3 -width 70 -wrap word
  grid $t.l1 $t.who -sticky w -padx 10 -pady 4
  grid $t.l2 $t.what -sticky nw -padx 10 -pady 4
  frame $t.f
  button $t.f.ok -text "Save" -default active -command [list xsch::save_now $t $sch]
  button $t.f.no -text "Do not save" -command [list destroy $t]
  pack $t.f.no $t.f.ok -side right -padx 4
  grid $t.f -columnspan 2 -sticky e -padx 8 -pady {4 10}
  bind $t <Escape> [list destroy $t]
  focus $t.what
}

proc xsch::save_now {t sch} {
  variable here
  set who [string trim [$t.who get]]
  set what [string trim [regsub -all {\s+} [$t.what get 1.0 end] { }]]
  if {$what eq {}} {$t.l2 configure -fg #c62828 -text "What was done?"; focus $t.what; return}
  destroy $t
  catch {file mkdir [file dirname [author_file]]; set f [open [author_file] w]; puts $f $who; close $f}
  xschem save
  if {[catch {tool stamp $sch --by $who --what $what} msg]} {
    tk_messageBox -icon warning -message "The sheet is saved, but its history could not be written:\n$msg"
    return
  }
  xschem reload
  xschem redraw
  # what the check of the rules says about the saved sheet
  if {[string trim $msg] ne {}} {
    set t .xschfound
    catch {destroy $t}
    toplevel $t
    wm title $t "Saved. The check of the rules found:"
    text $t.b -height [expr {min(16, [llength [split $msg \n]] + 1)}] -width 110 -wrap word
    $t.b insert end $msg
    $t.b configure -state disabled
    button $t.ok -text "Close" -command [list destroy $t]
    pack $t.b -padx 10 -pady {10 4} -fill both -expand 1
    pack $t.ok -anchor e -padx 10 -pady {0 8}
    bind $t <Escape> [list destroy $t]
  }
}

# ---- Values: reading ------------------------------------------------------------------------------------------------------------------------------------------------------------
# a list of plots: {title xlab x0 x1 {{name unit xs ys} ...}}
proc xsch::parse {t} {
  set out {}
  set lines [split $t \n]
  for {set i 0} {$i < [llength $lines]} {incr i} {
    set w [split [lindex $lines $i] \t]
    switch -- [lindex $w 0] {
      plot {if {[info exists p]} {lappend out [list {*}$p $cs]}; set p [lrange $w 2 5]; set cs {}}
      curve {lappend cs [list [lindex $w 1] [lindex $w 2] [split [lindex $lines [incr i]] { }] [split [lindex $lines [incr i]] { }]]}
    }
  }
  if {[info exists p]} {lappend out [list {*}$p $cs]}
  return $out
}

proc xsch_values {sheet {n 1}} {
  set f [file join $xsch::here waves $sheet.txt]
  if {[catch {open $f} h]} {tk_messageBox -message "There are no curves for the sheet $sheet."; return}
  fconfigure $h -encoding utf-8
  set t [read $h]
  close $h
  xsch::viewer $sheet [xsch::parse $t] [expr {$n - 1}]
}

proc xsch::own_run {w} {
  variable here
  variable W
  set start [file join $::netlist_dir $W($w,sheet).raw]
  if {![file exists $start]} {
    set start [tk_getOpenFile -title "Result of a simulation (.raw)" -initialdir $::netlist_dir -filetypes {{{ngspice raw file} .raw} {{all} *}}]
    if {$start eq {}} return
  }
  if {[catch {tool curves $start} names]} {tk_messageBox -icon error -message $names; return}
  set names [split $names \n]
  set t $w.pick
  catch {destroy $t}
  toplevel $t
  wm title $t "Signals of [file tail $start]"
  entry $t.find
  listbox $t.l -selectmode extended -height 24 -width 44 -yscrollcommand [list $t.s set] -exportselection 0
  scrollbar $t.s -command [list $t.l yview]
  button $t.ok -text "Show" -command [list xsch::show_run $w $t $start]
  grid $t.find - -sticky ew -padx 6 -pady 4
  grid $t.l $t.s -sticky nsew
  grid $t.ok - -sticky e -padx 6 -pady 6
  grid rowconfigure $t 1 -weight 1
  grid columnconfigure $t 0 -weight 1
  set W($w,names) $names
  $t.l insert end {*}$names
  set now [lmap c [lindex $W($w,plots) $W($w,k) 4] {lindex $c 0}]
  foreach n $now {foreach q [list $n v($n) i($n)] {set i [lsearch -exact -nocase $names $q]; if {$i >= 0} {$t.l selection set $i; $t.l see $i}}}
  bind $t.find <KeyRelease> [list xsch::filter $w $t]
  bind $t.l <Double-1> [list xsch::show_run $w $t $start]
}

proc xsch::filter {w t} {
  variable W
  $t.l delete 0 end
  foreach n $W($w,names) {if {[string match -nocase *[$t.find get]* $n]} {$t.l insert end $n}}
}

proc xsch::show_run {w t f} {
  variable here
  set names [lmap i [$t.l curselection] {$t.l get $i}]
  if {![llength $names]} return
  $t.ok configure -text "reads ..." -state disabled
  update
  if {[catch {tool curves $f {*}$names} r]} {tk_messageBox -icon error -message $r; destroy $t; return}
  destroy $t
  viewer "[file tail $f], your own run" [parse $r] 0
}

# ---- Values: the window -----------------------------------------------------------------------------------------------------------------------------------------------------------
proc xsch::viewer {sheet plots k} {
  variable W
  variable count
  set w .xschw[incr count]
  toplevel $w -bg #101418
  wm title $w "Values: $sheet"
  wm geometry $w 1180x640
  set W($w,sheet) $sheet
  set W($w,plots) $plots
  set W($w,strips) 0
  frame $w.top -bg #1c2228
  ttk::combobox $w.top.which -state readonly -width 70 -values [lmap p $plots {lindex $p 0}]
  $w.top.which current [expr {max(0, min($k, [llength $plots] - 1))}]
  bind $w.top.which <<ComboboxSelected>> [list xsch::choose $w]
  checkbutton $w.top.st -text "each curve in its own strip" -variable xsch::W($w,strips) -command [list xsch::draw $w] -bg #1c2228 -fg #dddddd -selectcolor #1c2228 -activebackground #1c2228 -activeforeground white
  button $w.top.all -text "Whole" -command [list xsch::whole $w]
  button $w.top.run -text "My last run ..." -command [list xsch::own_run $w]
  pack $w.top.which $w.top.st $w.top.all $w.top.run -side left -padx 4 -pady 4
  canvas $w.c -bg #000000 -highlightthickness 0 -cursor crosshair
  text $w.t -width 58 -bg #101418 -fg #dddddd -font {{Liberation Mono} 10} -relief flat -state disabled -cursor arrow -wrap none
  label $w.help -bg #101418 -fg #8a949e -anchor w -text "Mouse: values.   Click: mark A.   Right click: mark B.   Drag: zoom.   Wheel: zoom.   Double click: whole.   Click on a name at the right: curve on or off."
  pack $w.top -side top -fill x
  pack $w.help -side bottom -fill x
  pack $w.t -side right -fill y
  pack $w.c -side left -fill both -expand 1
  bind $w.c <Configure> [list xsch::draw $w]
  bind $w.c <Motion> [list xsch::move $w %x]
  bind $w.c <ButtonPress-1> [list xsch::press $w %x]
  bind $w.c <B1-Motion> [list xsch::drag $w %x]
  bind $w.c <ButtonRelease-1> [list xsch::release $w %x]
  bind $w.c <Double-1> [list xsch::whole $w]
  bind $w.c <ButtonPress-3> [list xsch::mark $w B %x]
  bind $w.c <MouseWheel> [list xsch::wheel $w %x %D]
  bind $w.c <ButtonPress-4> [list xsch::wheel $w %x 1]
  bind $w.c <ButtonPress-5> [list xsch::wheel $w %x -1]
  bind $w <Destroy> [list xsch::gone $w %W]
  choose $w
  return $w
}

proc xsch::gone {w what} {variable W; if {$what eq $w} {array unset W $w,*}}

proc xsch::choose {w} {
  variable W
  variable colours
  set W($w,k) [$w.top.which current]
  lassign [lindex $W($w,plots) $W($w,k)] W($w,title) W($w,xlab) W($w,x0) W($w,x1) W($w,curves)
  set W($w,on) [lrepeat [llength $W($w,curves)] 1]
  set W($w,col) {}
  for {set i 0} {$i < [llength $W($w,curves)]} {incr i} {lappend W($w,col) [lindex $colours [expr {$i % [llength $colours]}]]}
  array unset W $w,A
  array unset W $w,B
  whole $w
}

proc xsch::whole {w} {variable W; set W($w,a) $W($w,x0); set W($w,b) $W($w,x1); array unset W $w,p; draw $w}

proc xsch::nice {a b n} {
  if {$b <= $a} {return $a}
  set s [expr {pow(10, floor(log10(($b - $a) / double($n))))}]
  foreach k {1 2 5 10 20} {if {($b - $a) / ($s * $k) <= $n} {set s [expr {$s * $k}]; break}}
  set out {}
  for {set i [expr {int(ceil($a / $s - 1e-9))}]} {$i * $s <= $b + 1e-9 * $s} {incr i} {lappend out [format %.6g [expr {$i * $s}]]}
  return $out
}

proc xsch::X {w x} {variable W; expr {$W($w,L) + ($x - $W($w,a)) / double($W($w,b) - $W($w,a)) * ($W($w,R) - $W($w,L))}}
proc xsch::unX {w p} {variable W; expr {$W($w,a) + ($p - $W($w,L)) / double($W($w,R) - $W($w,L)) * ($W($w,b) - $W($w,a))}}

# the lowest and highest value of a curve in the part that is shown
proc xsch::range {w c} {
  variable W
  lassign $c - - xs ys
  set i [expr {max(0, [lsearch -real -sorted -bisect $xs $W($w,a)])}]
  set j [expr {min([llength $xs] - 1, [lsearch -real -sorted -bisect $xs $W($w,b)] + 1)}]
  set q [lsort -real [lrange $ys $i $j]]
  return [list [lindex $q 0] [lindex $q end] $i $j]
}

proc xsch::draw {w} {
  variable W
  if {![winfo exists $w.c]} return
  set c $w.c
  $c delete all
  set W($w,L) 70
  set W($w,R) [expr {[winfo width $c] - 14}]
  set top 14
  set low [expr {[winfo height $c] - 34}]
  if {$W($w,R) - $W($w,L) < 50 || $low - $top < 50} return
  foreach v [nice $W($w,a) $W($w,b) 9] {
    set p [X $w $v]
    $c create line $p $top $p $low -fill #333a41
    $c create text $p [expr {$low + 4}] -anchor n -text $v -fill #c8d0d8 -font {{Liberation Sans} 9}
  }
  $c create text $W($w,R) [expr {$low + 18}] -anchor ne -text $W($w,xlab) -fill #8a949e -font {{Liberation Sans} 9}
  set shown {}
  foreach q $W($w,curves) on $W($w,on) {if {$on} {lappend shown $q}}
  if {![llength $shown]} return
  set W($w,place) {}
  # one frame for all curves, or a strip for each
  if {!$W($w,strips)} {
    set lo {}
    set hi {}
    foreach q $shown {lassign [range $w $q] a b; lappend lo $a; lappend hi $b}
    set bands [list [list $top $low [lindex [lsort -real $lo] 0] [lindex [lsort -real $hi] end]]]
  } else {
    set h [expr {($low - $top) / double([llength $shown])}]
    set k 0
    foreach q $shown {lassign [range $w $q] a b; lappend bands [list [expr {$top + $h * $k + 4}] [expr {$top + $h * ($k + 1) - 4}] $a $b]; incr k}
  }
  set n 0
  foreach q $W($w,curves) on $W($w,on) col $W($w,col) {
    if {!$on} {lappend W($w,place) {}; continue}
    lassign [lindex $bands [expr {$W($w,strips) ? $n : 0}]] y0 y1 a b
    if {$b - $a < 1e-12 * max(1.0, abs($b))} {set a [expr {$a - 0.5}]; set b [expr {$b + 0.5}]} else {set d [expr {($b - $a) * 0.06}]; set a [expr {$a - $d}]; set b [expr {$b + $d}]}
    if {$n == 0 || $W($w,strips)} {
      foreach v [nice $a $b [expr {$W($w,strips) ? max(2, int(($y1 - $y0) / 28)) : 9}]] {
        set p [expr {$y1 - ($v - $a) / ($b - $a) * ($y1 - $y0)}]
        $c create line $W($w,L) $p $W($w,R) $p -fill #262c32
        $c create text [expr {$W($w,L) - 6}] $p -anchor e -text $v -fill [expr {$W($w,strips) ? $col : {#c8d0d8}}] -font {{Liberation Sans} 9}
      }
      $c create rectangle $W($w,L) $y0 $W($w,R) $y1 -outline #4a535c
      if {$W($w,strips)} {$c create text [expr {$W($w,L) + 6}] [expr {$y0 + 3}] -anchor nw -text [lindex $q 0] -fill $col -font {{Liberation Sans} 9 bold}}
    }
    lappend W($w,place) [list $y0 $y1 $a $b]
    lassign $q - - xs ys
    lassign [range $w $q] - - i j
    # every column of dots keeps its lowest and highest value: no peak is lost and no curve has more lines than the window has dots
    set pts {}
    if {$j - $i < 3 * ($W($w,R) - $W($w,L))} {
      foreach x [lrange $xs $i $j] y [lrange $ys $i $j] {lappend pts [X $w $x] [expr {$y1 - ($y - $a) / ($b - $a) * ($y1 - $y0)}]}
    } else {
      set at -1
      foreach x [lrange $xs $i $j] y [lrange $ys $i $j] {
        set p [expr {int([X $w $x])}]
        if {$p != $at} {
          if {$at >= 0} {foreach v [list $first $mn $mx $y] {lappend pts $at [expr {$y1 - ($v - $a) / ($b - $a) * ($y1 - $y0)}]}}
          set at $p; set first $y; set mn $y; set mx $y
        } elseif {$y < $mn} {set mn $y} elseif {$y > $mx} {set mx $y}
      }
      lappend pts $at [expr {$y1 - ($mn - $a) / ($b - $a) * ($y1 - $y0)}] $at [expr {$y1 - ($mx - $a) / ($b - $a) * ($y1 - $y0)}]
    }
    if {[llength $pts] >= 4} {$c create line {*}$pts -fill $col -width 1.5 -tags curve}
    incr n
  }
  # what runs out of the frame at both sides
  $c create rectangle 0 0 $W($w,L) [expr {$top - 1}] -fill #000000 -outline {}
  $c raise curve
  foreach m {A B} {if {[info exists W($w,$m)]} {line $w $m $W($w,$m)}}
  table $w
}

proc xsch::line {w m x} {
  variable W
  $w.c delete m$m
  if {$x < $W($w,a) || $x > $W($w,b)} return
  set p [X $w $x]
  set col [dict get {A #ffffff B #ffd54f M #78909c} $m]
  $w.c create line $p 14 $p [expr {[winfo height $w.c] - 34}] -fill $col -tags m$m -dash [expr {$m eq {M} ? {3 3} : {}}]
  if {$m ne {M}} {$w.c create text $p 2 -anchor n -text $m -fill $col -tags m$m -font {{Liberation Sans} 9 bold}}
  foreach q $W($w,curves) z $W($w,place) col $W($w,col) {
    if {$z eq {}} continue
    lassign $z y0 y1 a b
    set v [at $q $x]
    if {$v eq {}} continue
    set y [expr {$y1 - ($v - $a) / ($b - $a) * ($y1 - $y0)}]
    $w.c create oval [expr {$p - 3}] [expr {$y - 3}] [expr {$p + 3}] [expr {$y + 3}] -fill $col -outline #000000 -tags m$m
  }
}

# value of a curve at x, on the line between its two points
proc xsch::at {q x} {
  lassign $q - - xs ys
  set i [lsearch -real -sorted -bisect $xs $x]
  if {$i < 0 || $x > [lindex $xs end] + 1e-9 * abs([lindex $xs end])} {return {}}
  set a [lindex $xs $i]; set b [lindex $xs $i+1]
  if {$b eq {} || $b == $a} {return [lindex $ys $i]}
  expr {[lindex $ys $i] + ([lindex $ys $i+1] - [lindex $ys $i]) * ($x - $a) / double($b - $a)}
}

proc xsch::show {v} {if {$v eq {}} {return -}; return [format %.5g $v]}

proc xsch::table {w {x {}}} {
  variable W
  set t $w.t
  $t configure -state normal
  $t delete 1.0 end
  set A [expr {[info exists W($w,A)] ? $W($w,A) : {}}]
  set B [expr {[info exists W($w,B)] ? $W($w,B) : {}}]
  if {$x ne {}} {set W($w,m) $x} elseif {[info exists W($w,m)]} {set x $W($w,m)}
  $t tag configure h -foreground #8a949e
  $t insert end [format " %-17s%10s%10s%10s%10s\n" {} mouse A B B-A] h
  set d [expr {$A ne {} && $B ne {} ? $B - $A : {}}]
  $t insert end [format " %-17s%10s%10s%10s%10s\n" [string range $W($w,xlab) 0 15] [show $x] [show $A] [show $B] [show $d]]
  set u [lindex [split $W($w,xlab)] 0]
  if {$d ne {} && $d != 0 && $u in {ps ns us s ms}} {
    set f [expr {1.0 / abs($d) * [dict get {ps 1e6 ns 1e3 us 1 ms 1e-3 s 1e-6} $u]}]
    $t insert end [format " %-17s%10s%10s%10s%10s\n" "1/(B-A), MHz" {} {} {} [show $f]] h
  }
  $t insert end \n
  set i 0
  foreach q $W($w,curves) on $W($w,on) col $W($w,col) {
    $t tag configure c$i -foreground [expr {$on ? $col : {#555b61}}]
    $t tag bind c$i <Button-1> [list xsch::toggle $w $i]
    set v {}
    foreach z [list $x $A $B] {lappend v [expr {$z eq {} ? {} : [at $q $z]}]}
    lassign $v m a b
    set u [lindex $q 1]
    $t insert end [format " %-17s%10s%10s%10s%10s %s\n" [string range [lindex $q 0] 0 16] [show $m] [show $a] [show $b] [show [expr {$a ne {} && $b ne {} ? $b - $a : {}}]] [expr {$u in {V A} ? $u : {}}]] c$i
    incr i
  }
  $t configure -state disabled
}

proc xsch::toggle {w i} {variable W; lset W($w,on) $i [expr {![lindex $W($w,on) $i]}]; draw $w}

proc xsch::move {w p} {
  variable W
  if {![info exists W($w,place)] || $p < $W($w,L) || $p > $W($w,R)} return
  set x [unX $w $p]
  line $w M $x
  table $w $x
}

proc xsch::press {w p} {variable W; set W($w,p) $p}

proc xsch::drag {w p} {
  variable W
  if {![info exists W($w,p)]} return
  $w.c delete zoom
  $w.c create rectangle $W($w,p) 14 $p [expr {[winfo height $w.c] - 34}] -outline #ffffff -dash {4 3} -tags zoom
}

proc xsch::release {w p} {
  variable W
  if {![info exists W($w,p)]} return
  set q $W($w,p)
  unset W($w,p)
  $w.c delete zoom
  if {abs($p - $q) < 5} {mark $w A $p; return}
  set a [unX $w [expr {min($p, $q)}]]
  set b [unX $w [expr {max($p, $q)}]]
  set W($w,a) [expr {max($a, $W($w,x0))}]
  set W($w,b) [expr {min($b, $W($w,x1))}]
  draw $w
}

proc xsch::mark {w m p} {
  variable W
  if {$p < $W($w,L) || $p > $W($w,R)} return
  set W($w,$m) [unX $w $p]
  line $w $m $W($w,$m)
  table $w
}

proc xsch::wheel {w p d} {
  variable W
  set x [unX $w $p]
  set k [expr {$d > 0 ? 0.8 : 1.25}]
  set a [expr {max($W($w,x0), $x - ($x - $W($w,a)) * $k)}]
  set b [expr {min($W($w,x1), $x + ($W($w,b) - $x) * $k)}]
  if {$b - $a < 1e-7 * ($W($w,x1) - $W($w,x0))} return
  set W($w,a) $a
  set W($w,b) $b
  draw $w
}

# ---- in the window ------------------------------------------------------------------------------------------------------------------------------------------------------------------
proc xsch::install {} {
  if {![info exists ::has_x] || ![winfo exists .]} return
  set top [xschem get top_path]
  if {[winfo exists $top.menubar] && ![winfo exists $top.menubar.xsch]} {
    ::menu $top.menubar.xsch -tearoff 0
    $top.menubar.xsch add command -label "Check and save ..." -command xsch::check_and_save
    $top.menubar.xsch add command -label "Values of this sheet's plots" -command {xsch_values [file rootname [file tail [xschem get schname]]]}
    catch {$top.menubar insert Netlist cascade -label Sheet -menu $top.menubar.xsch}
  }
  if {[winfo exists $top.toolbar] && ![winfo exists $top.toolbar.bXschSave]} {
    button $top.toolbar.bXschSave -text "Check and save" -relief groove -command xsch::check_and_save
    button $top.toolbar.bXschValues -text "Values" -relief groove -command {xsch_values [file rootname [file tail [xschem get schname]]]}
    pack $top.toolbar.bXschSave $top.toolbar.bXschValues -side left -padx 2
  }
}
append ::user_startup_commands "\ncatch {xsch::install}\n"
