from my_agent import agent

def main():
    print("SmartFlow AI Started (type 'exit' to stop)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        response = agent(user_input)
        print("\nAI:", response, "\n")


if __name__ == "__main__":
    main()