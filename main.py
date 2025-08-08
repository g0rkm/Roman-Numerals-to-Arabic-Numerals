import sys
RomanNumerals={"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}

def changeNumerals():
    RomanNumerals
    numeral_input=input("Roman Numeral (type exit to quit): ").lower()
    if numeral_input=="exit":
        sys.exit()
    else:
        numeral_input=numeral_input.upper()

    step_counter=1
    max_step=len(numeral_input)-1
    same_number_counter=1
    result=0

    while step_counter<=max_step:
        if numeral_input[step_counter]==numeral_input[step_counter-1]:
            same_number_counter+=1
            if same_number_counter>3:
                return print("enter valid number")
        else:
            same_number_counter=1

        if numeral_input[step_counter] in ["V", "L", "D"] and numeral_input.count(numeral_input[step_counter]) > 1:
            return print("enter valid number")

        step_counter+=1

    for ch in numeral_input:
        if ch not in RomanNumerals.keys():
            return print("enter valid number",f"{ch} is not defined")

    step_counter=0

    while step_counter<=max_step:
        if step_counter==max_step:
            result+=RomanNumerals[numeral_input[step_counter]]
            break

        elif RomanNumerals[numeral_input[step_counter]]<RomanNumerals[numeral_input[step_counter+1]]:
            result+=RomanNumerals[numeral_input[step_counter+1]]-RomanNumerals[numeral_input[step_counter]]
            step_counter+=2
        else:
            result+=RomanNumerals[numeral_input[step_counter]]
            step_counter+=1

    print(result)

while True:
    changeNumerals()