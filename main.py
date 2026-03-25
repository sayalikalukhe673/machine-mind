from fastapi import FastAPI
import os
from dotenv import load_dotenv

from models import TicketCreate,Ticket 
from services import AIService 

load_dotenv()

aiservice = AIService()
tickets_db=[]


app = FastAPI(title= "AI App")


@app.get("/health")
def health():
    return {"msg":"backend is running"}



@app.post("/tickets")
def tickets(tickets: TicketCreate):
    tickets_id = len(tickets_db) + 1


    prompt=f"""
you are a support agent,given a problem by user you should answer it
politely , clrearly and consisely .

user query:
title: {tickets.title}
description: {tickets.description}


"""

    response=aiservice.generate_reply(prompt)

    new_Ticket=Ticket(
        title=Ticket.title,
        description=Ticket.description,
        id=tickets_id,
        ai_reply=response)
    tickets_db.append(new_Ticket)
    return{
        "msg":"Ticket created succesfully",
        "Ticket":new_Ticket
    }


@app.get("/tickets")
def tickets():
    return tickets_db
    

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):

    new_title = ticket.title.strip().lower()
    new_desc = ticket.description.strip().lower()

    for existing in tickets_db:
        existing_title = existing.title.strip().lower()
        existing_desc = existing.description.strip().lower()

        if new_title == existing_title and new_desc == existing_desc:
            return {
                "msg": "This ticket already exists",
                "existing_ticket": existing
            }

    ticket_id = len(tickets_db) + 1

    prompt = f"""
    You are a support agent.
    Reply politely and clearly.

    Title: {ticket.title}
    Description: {ticket.description}
    """

    ai_reply = aiservice.generate_reply(prompt)

    new_ticket = Ticket(
        id=ticket_id,
        title=ticket.title,
        description=ticket.description,
        ai_reply=ai_reply
    )

    tickets_db.append(new_ticket)

    return {
        "msg": "Ticket created successfully",
        "ticket": new_ticket
    }
