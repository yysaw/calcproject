a = float(input('Введите первое число: '))
b = float(input('Введите второе число: '))

while True:
    op = input('Введите действие | < + > | < - > | < * > | < / > | < ** > | < // > | < % > | < == > | < != > | \n'
    ' < > > | < < > | < <= > | < >= > | < & > | < | > | < ^ > | < ~ > | < << > | < >> > | < and > | < or > | < not > |): ').strip()
    result = None

    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        if b == 0:
            print('Ошибка: деление на ноль!')
            continue
        result = a / b
    elif op == '**':
        result = a ** b
    elif op == '//':
        if b == 0:
            print('Ошибка: деление на ноль!')
            continue
        result = a // b
    elif op == '%':
        if b == 0:
            print('Ошибка: деление на ноль!')
            continue
        result = a % b
    elif op == '==':
        result = a == b
    elif op == '!=':
        result = a != b
    elif op == '>':
        result = a > b
    elif op == '<':
        result = a < b
    elif op == '>=':
        result = a >= b
    elif op == '<=':
        result = a <= b
    elif op == '&':
        ai = int(a); bi = int(b)
        result = ai & bi
    elif op == '|':
        ai = int(a); bi = int(b)
        result = ai | bi
    elif op == '^':
        ai = int(a); bi = int(b)
        result = ai ^ bi
    elif op == '~':
        ai = int(a)
        result = ~ai
    elif op == '<<':
        ai = int(a); bi = int(b)
        if bi < 0:
            print('Ошибка: сдвиг на отрицательное число!')
            continue
        result = ai << bi
    elif op == '>>':
        ai = int(a); bi = int(b)
        if bi < 0:
            print('Ошибка: сдвиг на отрицательное число!')
            continue
        result = ai >> bi
    elif op == 'and':
        result = bool(a) and bool(b)
    elif op == 'or':
        result = bool(a) or bool(b)
    elif op == 'not':
        result = not bool(a)
    

    else:
        print('Неизвестный оператор!')
        continue

    print('Результат:', result)
    break
