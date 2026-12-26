from dotenv import load_dotenv

# import os   #help to read the values of the api keys in the env

load_dotenv()  # it'll look for the env file and load the env variables api keys


def main():
    print("Hello from aipythonproject!")
    # print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
