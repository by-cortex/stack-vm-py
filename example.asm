push 5
loop:
  push 67
  print

  dec
  dup
  jnz loop
  jmp exit

push 228
print
halt

exit:
  push 777
  push 777
  print
  halt

; Закончить метки
; Пуш на гитхаб
; Проверка аргументов
