

import asyncio

import rich
from connection import config
from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel


class user(BaseModel):
    user_name : str
    profession : str


personone = user(
    user_name = "Ali",
    profession = "Patient")


persontwo = user(
    user_name = "noor",
    profession = "student")


personthree = user(
    user_name = "ayesha",
    profession = "doctor")

async def dynamic_instructions(ctx:RunContextWrapper[user],agent:Agent):
  if ctx.context.profession == "Patient":
      return """
       Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring.
       """
  elif ctx.context.profession == "Student":
       return """
         Use moderate medical terminology with explanations. Include learning opportunities.
               """
  elif ctx.context.profession == "doctor":
          return """
         Use full medical terminology, abbreviations, and clinical language. Be concise and professional."""
  

Medical_consultant = Agent(
    name = "Medical Consultant",
    instructions=dynamic_instructions

)

async def main():
    with trace ("medical Agent"):
     result = await Runner.run(
        Medical_consultant,
        input= input(" type here  :"),
        run_config= config,
        context= personthree
    )
    rich.print(result.final_output)
        

if __name__ == "__main__":
    asyncio.run(main())

    