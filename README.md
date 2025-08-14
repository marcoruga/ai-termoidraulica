# Automated Gmail Responder

This application automates replies to your Gmail messages by using a knowledge base built from your documents and a website. It reads your unread emails, generates a response using an AI service, and creates a draft reply in your Gmail, ready for you to review and send.

## Features

- Reads unread emails from your Gmail inbox.
- Builds a knowledge base from PDF documents, a website, and a custom instructions file.
- Uses a simple RAG (Retrieval-Augmented Generation) system to find relevant information.
- Interacts with an AI service (pluggable) to generate natural-sounding responses.
- Creates draft replies in your Gmail, threaded to the original conversation.

## How It Works

1.  **Authentication**: The application uses OAuth 2.0 to securely connect to your Gmail account.
2.  **Knowledge Base Creation**: It reads all documents from the `pdf_documents/` directory, the content of the `website/` directory, and the `instructions.txt` file. It then builds a searchable TF-IDF index from this content.
3.  **Email Processing**: It fetches your unread emails. For each email, it uses the subject and body as a query to find the most relevant document from the knowledge base.
4.  **Response Generation**: The content of the relevant document is then passed to an AI service, which generates a draft response.
5.  **Draft Creation**: The generated response is saved as a draft in your Gmail account.

## Setup Instructions

### 1. Prerequisites

- Python 3.6+
- A Google account with a Gmail inbox.

### 2. Get Gmail API Credentials

To access your Gmail account, you need to enable the Gmail API and download a `credentials.json` file.

1.  **Go to the Google Cloud Console**: [https://console.cloud.google.com/](https://console.cloud.google.com/)
2.  **Create a new project**.
3.  **Enable the Gmail API**: In the project dashboard, go to "APIs & Services" > "Enable APIs and Services", search for "Gmail API", and enable it.
4.  **Create credentials**:
    - Go to "APIs & Services" > "Credentials".
    - Click "Create Credentials" > "OAuth client ID".
    - If prompted, configure the consent screen. Choose "External" and provide an app name, user support email, and developer contact information. You don't need to fill out everything for a personal-use app.
    - For the application type, select **"Desktop app"**.
    - Give it a name (e.g., "Gmail Responder Client").
    - Click "Create".
5.  **Download `credentials.json`**: A window will pop up with your client ID and secret. Click the **"Download JSON"** button on the right.
6.  **Move the file**: Rename the downloaded file to `credentials.json` and place it in the root directory of this project.

### 3. Install Dependencies

Install all the required Python libraries using `pip`:

```bash
pip install -r requirements.txt
```

### 4. Add Your Knowledge Base Documents

-   **PDFs**: Place any PDF documents you want to be part of the knowledge base into the `pdf_documents/` directory.
-   **Website**: The content of the `website/` directory is also included. You can modify the HTML files there as needed.
-   **Instructions**: Add any custom, high-level instructions to the `instructions.txt` file.

### 5. Run the Application

Once you have completed the setup, you can run the application from your terminal:

```bash
python main.py
```

The first time you run it, a browser window will open, asking you to authorize the application to access your Gmail account. Log in and grant the permissions. The application will then create a `token.json` file to store your credentials for future runs.

## Customizing the AI

The `ai_service.py` module is designed to be easily swappable. By default, it uses a mock service. To connect it to a real AI like OpenAI's GPT, you would:

1.  Modify `ai_service.py` to call the OpenAI API.
2.  Add your OpenAI API key, probably through an environment variable or a configuration file.
3.  Update the `generate_response` function to format the prompt and parse the response from the API.
