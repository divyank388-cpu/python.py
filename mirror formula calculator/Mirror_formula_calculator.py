# the mirror formula calculator 
def mirror_calculator():
    f_input = input("Enter the focal length of the mirror or mark x if you want to calculate it: ")
    v_input = input("Enter the distance of the object from the mirror or mark x if you want to calculate it: ")
    u_input = input("Enter the distance of the image from the mirror or mark x if you want to calculate it: ")
    mirror = input("Enter the type of mirror (concave/convex): ").strip().lower()

    if mirror == "concave":
        if f_input.lower() != 'x':
            f = -abs(float(f_input))
        if u_input.lower() != 'x':
            u = -abs(float(u_input))

        if v_input.lower() != 'x':
            image_nature = input("Is the image real or virtual? (real/virtual): ").strip().lower()
            if image_nature == "real":
                v = abs(float(v_input))
            elif image_nature == "virtual":
                v = -abs(float(v_input))
            else:
                print("Invalid image nature. Please enter 'real' or 'virtual'.")
                return
    elif mirror == "convex":
        if f_input.lower() != 'x':
            f = abs(float(f_input))
        if u_input.lower() != 'x':
            u = -abs(float(u_input))
        if v_input.lower() != 'x':
            v = -abs(float(v_input))
    else:
        print("Invalid mirror type. Please enter 'concave' or 'convex'.")
        return

    if f_input.lower() == "x":
        f = 1 / ((1 / v) + (1 / u))
        print(f"The focal length of the {mirror} mirror is: {f:.2f}")
    elif v_input.lower() == "x":
        v = 1 / ((1 / f) - (1 / u))
        print(f"The distance of the image from the {mirror} mirror is: {v:.2f}")
    elif u_input.lower() == "x":
        u = 1 / ((1 / f) - (1 / v))
        print(f"The distance of the object from the {mirror} mirror is: {u:.2f}")
    else:
        print("No value to calculate. Enter 'x' for one unknown.")

if __name__ == "__main__":
    mirror_calculator()
