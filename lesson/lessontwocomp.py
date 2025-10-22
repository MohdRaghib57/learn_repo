subject = "Botany"
ch1_of_bot = "Cell"
qdone = 0
is_complete = False


print(type(subject))
print(type(ch1_of_bot))
print(type(qdone))
print(type(is_complete))

print(f"Current subject : {subject}")
print(f"Chapter 1: {ch1_of_bot}")
print(f"Number of questions done = {qdone}.")
if is_complete:
    print("Revise one more time.")
else:
    print("Complete it as soon as possible.")


subject2 = "Physics"
topic_of_phy = "angles"
angle1 = 23
angle2 = 37
angle3 = 53
angle4 = 55.56
num_of_ball = 3
is_angle_in_degrees = True
#print(type(angle1))
#print(type(angle4))

#reassining var:- angle1, angele4 and num_of_ball to float(), int() and str() respectively
angle1 = float(angle1)
angle4 = int(angle4)
num_of_ball = str(num_of_ball)


print(type(num_of_ball))

angle1 += 0.73
angle4 += 5
num_of_ball += "-BALLS"

print(subject2)
print(topic_of_phy)
print(f"{angle1} degrees")
print(f"{angle4} degrees")
print(num_of_ball)

x = 30
x += 30.5
print(f"{x}degrees")
print(type(x))













