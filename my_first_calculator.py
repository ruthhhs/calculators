def kalkulator(a, b, oper) :
    if oper == '+' :
        return a + b
    elif oper == '-' :
       return a - b
    elif oper == '*' :
        return a * b
    elif oper == '^' :
        return a ** b
    elif oper == '/' :
        if b == 0 :
            return "Error"
        else :
            return a / b
    elif oper == '//' :
        if b == 0 :
            return "Error"
        else :
            return a // b
    elif oper == '%' :
        if b == 0 :
            return "Error"
        else :
            return a % b