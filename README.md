# goit-pyweb-hw-08

Python Web Module 8 homework project using MongoDB, MongoEngine, RabbitMQ, and Faker.

## Features

### Part 1

* MongoDB database integration
* MongoEngine ODM models
* Import data from JSON files
* Store quotes with author references using `ReferenceField`
* Search quotes by:

  * author name
  * single tag
  * multiple tags
* Partial search support using `icontains`

### Part 2

* RabbitMQ message queue integration
* Producer/consumer architecture
* Generate fake contacts with Faker
* Simulate email sending
* Update contact status after message processing

---

## Technologies Used

* Python
* MongoDB
* MongoEngine
* RabbitMQ
* Docker
* Faker
* Pika

---

## Project Structure

```text
goit-pyweb-hw-08/
│
├── authors.json
├── quotes.json
├── models.py
├── seed.py
├── search_quotes.py
├── producer.py
├── consumer.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone repository

```bash
git clone <repository-url>
cd goit-pyweb-hw-08
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run MongoDB

```bash
docker run --name mongo-hw8 -p 27017:27017 -d mongo
```

---

## Run RabbitMQ

```bash
docker run -d --hostname rabbit-hw8 --name rabbit-hw8 -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```

---

## Load Data into MongoDB

```bash
python seed.py
```

---

## Quote Search

Run:

```bash
python search_quotes.py
```

Examples:

```text
name:Steve Martin
tag:life
tags:life,live
name:st
tag:li
exit
```

---

## RabbitMQ Producer

```bash
python producer.py
```

Generates fake contacts and sends messages to RabbitMQ queue.

---

## RabbitMQ Consumer

```bash
python consumer.py
```

Processes queue messages and simulates email sending.

---

## Requirements

```text
mongoengine
pymongo
pika
faker
```
