# main.py
# This is the main entry point for the application. It will orchestrate the
# process of reading emails, generating responses, and creating drafts.

import gmail_service
import rag_builder
import ai_service

def main():
    """
    Main function to run the email processing application.
    """
    print("Starting email processing application...")

    # 1. Build the knowledge base
    knowledge_base = rag_builder.build_knowledge_base()
    if not knowledge_base:
        print("Failed to build knowledge base. Exiting.")
        return

    # 2. Initialize the services
    gmail = gmail_service.get_service()
    if not gmail:
        print("Failed to connect to Gmail. Exiting.")
        return

    # The AI service can be configured with an API key if needed
    # For now, we use the mock service.
    ai = ai_service.get_ai_service()

    # 3. Fetch unread emails
    print("\nFetching unread emails...")
    unread_emails = gmail_service.get_unread_emails(gmail)

    if not unread_emails:
        print("No unread emails to process.")
    else:
        print(f"Found {len(unread_emails)} unread emails.")

    # 4. Process each email
    for email in unread_emails:
        print("-" * 50)
        print(f"Processing email from: {email['from']}")
        print(f"Subject: {email['subject']}")

        # 5. Find relevant context from the knowledge base
        context = rag_builder.query_knowledge_base(knowledge_base, email['body'])
        print(f"Found relevant context: '{context[:100]}...'")

        # 6. Generate a response using the AI service
        response_text = ai.generate_response(email['body'], context)
        print(f"Generated response: '{response_text}'")

        # 7. Create a draft reply in Gmail
        # The 'to' address should be the sender of the original email.
        # The subject should be a reply to the original subject.
        to_address = email['from']
        reply_subject = f"Re: {email['subject']}"

        print("Creating draft in Gmail...")
        gmail_service.create_draft(
            service=gmail,
            to=to_address,
            subject=reply_subject,
            body=response_text,
            original_message_id=email['id']
        )

    print("-" * 50)
    print("Email processing application finished.")

if __name__ == "__main__":
    main()
