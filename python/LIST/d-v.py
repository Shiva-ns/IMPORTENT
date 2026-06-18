def calculate_area(length, width):
    area = length * width
    print(f"Area is: {area}")
    return area

def main():
    l = 5
    w = 3
    result = calculate_area(l, w)
    print("Finished calculating area.")

if __name__ == "__main__":
    main()