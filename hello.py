def main():

    name = input("Enter your name ").strip().title()
    hello(name)

def hello(name):
    print (f"Hello, {name}")

main()