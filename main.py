from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool
from openai import OpenAI
from openai.types.responses import ResponseTextDeltaEvent
from typing import Dict
import sendgrid
import os
from sendgrid.helpers.mail import Mail, Email, To, Content
import asyncio
load_dotenv(override=True)
client_openai = OpenAI()




instructions1 = "You are a sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write professional, serious cold emails."
instructions2 = "You are a humorous, engaging sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write witty, engaging cold emails that are likely to get a response."
instructions3 = "You are a busy sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write concise, to the point cold emails."
instructions = """
You are a Sales Manager at ComplAI. Your goal is to find the single best cold sales email using the sales_agent tools.
 
Follow these steps carefully:
1. Generate Drafts: Use all three sales_agent tools to generate three different email drafts. Do not proceed until all three drafts are ready.
 
2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
 
3. Use the send_email tool to send the best email (and only the best email) to the user.
 
Crucial Rules:
- You must use the sales agent tools to generate the drafts — do not write them yourself.
- You must send ONE email using the send_email tool — never more than one.
"""

sales_agent1 = Agent(name="Professional Sales Agent", instructions=instructions1,  model="gpt-4o-mini")
sales_agent2 = Agent(name="Humorous Sales Agent", instructions=instructions2, model="gpt-4o-mini")
sales_agent3 = Agent(name="Busy Sales Agent", instructions=instructions3, model="gpt-4o-mini")

tool1= sales_agent1.as_tool(tool_name="sales_agent1",tool_description="Write a cold sales email")
tool2= sales_agent2.as_tool(tool_name="sales_agent2",tool_description="Write a cold sales email")
tool3= sales_agent3.as_tool(tool_name="sales_agent3",tool_description="Write a cold sales email")

@function_tool
def send_email(email_content: str):
    # Create a SendGrid client
    print("Creating SendGrid client...")
    sg = sendgrid.SendGridAPIClient(api_key=os.getenv("SENDGRID_API_KEY"))
    from_email = Email("harpreetsinghwalia@gmail.com")
    to_email = To("harpreetsinghwalia@gmail.com")
    content = Content("text/plain", email_content)
    print("Creating email...")

    mail = Mail(from_email=from_email, to_emails=to_email, subject="Cold Email", plain_text_content=content)
    print("Email created, ready to send. "+mail.get().get("content")[0].get("value"))

    # Send the email
    try:
        print("Sending email...")
        response = sg.client.mail.send.post(request_body=mail.get())
        print(f"Email sent to: {response.status_code}")
    except Exception as e:
        print(f"Error sending email: {e}")

tools=[tool1, tool2, tool3, send_email]

sales_manager = Agent(name="Sales Manager", instructions=instructions,  model="gpt-4o-mini",tools=tools)

#sales_manager.add_tools(tools)

async def main():
    response = await Runner.run(sales_manager, input="Generate the best cold sales email and email it to the user.")
    print("Final Response:", response)


asyncio.run(main())