def greet_custumer():
    print("welcome to lemonade stand")

    print("fresh lemonade made just for you")

greet_custumer()

price_per_cup=float(input("enter price in $"))

no_of_cups=int(input("enter the no of cups you need"))


def calculate (price,cups):


    total=price*cups

    return total

total_cost= calculate(price_per_cup,no_of_cups)


rounded= round(total_cost,2)


print(f"the total cost is{total_cost}")


amount_paid=float(input("enter the paid amount"))


def calculate_change (amount_paid,total_cost):


    change=amount_paid-total_cost


    return change 

change_due = calculate_change(amount_paid,total_cost)

roundedchange=round(change_due,2)

print(f"due amount is {roundedchange}")


def thankyou(cups):


    if cups>=5 :
        print("Wow big order")

    else :
        print("thank you")


thankyou(no_of_cups)




