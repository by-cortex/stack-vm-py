push 7        ; [ 7 ]
dup           ; [ 7, 7 ]
push 2        ; [ 7, 7, 2 ]
div           ; [ 7, 3 ]
push 2        ; [ 7, 3, 2 ]
mul           ; [ 7, 6 ]
sub           ; [ 1 ]
jz even       ; if val == 0

odd:
    push 0    ; [ 0 ]
    jmp done

even:
    push 1    ; [ 1 ]

done:
    print     ; res printed [ val ]
    halt      ; exit with code 0
