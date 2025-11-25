str_inp = input("Введите математическое действие: ") # + - / * ^
str_res = str_inp.replace("^", "**")
print(eval(str_res))
