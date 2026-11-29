push 5    ; [ 5 ] 
loop:
  dup       ; [ val, val ]
  print     ; val printed [ val ]
  dec       ; [ val - 1 ]
  dup       ; [ val, val ]
  jnz loop  ; if val != 0 -> goto loop label 
pop         ; remove 0 from stack [ ]
halt        ; exit with code 0
