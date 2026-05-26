import json

import pika

from models import Contact


connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)

channel = connection.channel()

channel.queue_declare(queue="email_queue")


def send_email(contact):
    print(f"Sending fake email to: {contact.email}")


def callback(ch, method, properties, body):
    message = json.loads(body)

    contact_id = message["contact_id"]

    contact = Contact.objects(id=contact_id).first()

    if contact:
        send_email(contact)

        contact.sent = True
        contact.save()

        print(f"Email sent to {contact.fullname}")


channel.basic_consume(
    queue="email_queue",
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for messages...")

channel.start_consuming()