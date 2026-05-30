stuffTheyGot = []

cost = 0


def ask_yes_no(question):
    ans = input(question)

    while ans != "yes" and ans != "no":
        print("That is not valid.")
        ans = input(question)

    return ans


def get_num_stuff(question):
    n = input(question)                         
    while n.isdigit() == False or int(n) <= 0: 
        print("That is not valid.")
        n = input(question)
#when the function is called the parameter value is 
#stored in "n" then checks if n is an integer and if it 
#is postive, through a combination of operators and 
#relational operator it will check the input is valid or 

    return int(n)


sandwichtype = input("What type of sandwich do you want?\nchicken, beef, tofu\n")
while sandwichtype != "chicken" and sandwichtype != "beef" and sandwichtype != "tofu":
    print("That is not a valid sandwich choice.")
    sandwichtype = input("What type of sandwich do you want?\nchicken, beef, tofu\n")
sandwichcount = get_num_stuff("How many sandwiches do you want?\n")
if sandwichtype == "chicken":
    cost = cost + (5.25 * sandwichcount)
    stuffTheyGot.append(str(sandwichcount) + " chicken sandwich")
if sandwichtype == "beef":
    cost = cost + (6.25 * sandwichcount)
    stuffTheyGot.append(str(sandwichcount) + " beef sandwich")
if sandwichtype == "tofu":
    cost = cost + (5.75 * sandwichcount)
    stuffTheyGot.append(str(sandwichcount) + " tofu sandwich")
beverage = ask_yes_no("Do you want a beverage?\nSay yes or no\n")

if beverage == "yes":
    size = input("What size do you want?\nsmall, medium, large\n")

    while size != "small" and size != "medium" and size != "large":
        print("That is not a valid size.")
        size = input("What size do you want?\nsmall, medium, large\n")

    drinkcount = get_num_stuff("How many drinks do you want?\n")

    if size == "small":
        cost = cost + (1.00 * drinkcount)
        stuffTheyGot.append(str(drinkcount) + " small drink")

    if size == "medium":
        cost = cost + (1.75 * drinkcount)
        stuffTheyGot.append(str(drinkcount) + " medium drink")

    if size == "large":
        cost = cost + (2.25 * drinkcount)
        stuffTheyGot.append(str(drinkcount) + " large drink")

if beverage == "no":
    size = ""


frenchfries = ask_yes_no("Would you like french fries?\nSay yes or no\n")
if frenchfries == "yes":
    friessize = input("What size french fries would you like?\nsmall, medium, large\n")
    while friessize != "small" and friessize != "medium" and friessize != "large":
        print("That is not a valid fries size.")
        friessize = input("What size french fries would you like?\nsmall, medium, large\n")

    if friessize == "small":
        megasize = ask_yes_no("Would you like to mega-size your fries?\nSay yes or no\n")

        if megasize == "yes":
            friessize = "large"

    friescount = get_num_stuff("How many fries do you want?\n")

    if friessize == "small":
        cost = cost + (1.00 * friescount)
        stuffTheyGot.append(str(friescount) + " small fries")

    if friessize == "medium":
        cost = cost + (1.50 * friescount)
        stuffTheyGot.append(str(friescount) + " medium fries")

    if friessize == "large":
        cost = cost + (2.00 * friescount)
        stuffTheyGot.append(str(friescount) + " large fries")

if frenchfries == "no":
    friessize = ""


ketchup = get_num_stuff("How many ketchup packets would you like?\nEach is $0.25\n")

cost = cost + (ketchup * 0.25)
stuffTheyGot.append(str(ketchup) + " ketchup packets")


if beverage == "yes" and frenchfries == "yes":
    cost = cost - 1.00
    stuffTheyGot.append("$1 combo discount")

print("\nYour order is:\n" + "\n".join(stuffTheyGot))
print("\nThe total cost is $" + str(round(cost, 2)))