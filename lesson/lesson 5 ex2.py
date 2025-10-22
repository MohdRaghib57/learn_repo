# asking if the user is hungry or not


ans = input("Are you hungry? (Y/N)").strip()

#.strip() --> simply take the actual input {even if u gave space it won't consider it}[chatGPT]


if ans == "Y" or ans == "y":
    print("Go and have some food.")
else:
    print("Then don't have food.")


# "==" --> eql to
# "=" --> assingement operator




