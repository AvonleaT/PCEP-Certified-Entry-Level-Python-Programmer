beatles = []
beatles.append("John Lennon")
beatles.append("George Harrison")
beatles.append("Paul McCartney")
# step 1
print("Step 1:", beatles)

# step 2
for i in range(2):
    name = input("Enter a band member: ")
    beatles.append(name)
print("Step 2:", beatles)
# step 3
print("Step 3:", beatles)
del beatles[4]
del beatles[3]

# step 4
print("Step 4:", beatles)
beatles.append("Ringo Starr")

# step 5
print("Step 5:", beatles)


# testing list legth
print("The Fab", len(beatles))
