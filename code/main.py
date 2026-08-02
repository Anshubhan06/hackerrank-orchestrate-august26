from agent import NotificationRouterAgent


def main():

    agent = NotificationRouterAgent()

    print("Loading datasets...")
    agent.load_data()

    print("Running Notification Router Agent...")
    output = agent.run()

    output.to_csv("output.csv", index=False)

    print("=" * 60)
    print("Completed Successfully")
    print(f"Processed {len(output)} messages")
    print("Saved output.csv")
    print("=" * 60)


if __name__ == "__main__":
    main()