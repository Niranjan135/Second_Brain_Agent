from Agents.agent_controller import handle_user_query


def main():

    print("\n🧠 Second Brain Agent Started")
    print("Type 'exit' to stop the program.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Agent stopped.")
            break

        response = handle_user_query(user_input)

        print("Agent:", response)


if __name__ == "__main__":
    main()