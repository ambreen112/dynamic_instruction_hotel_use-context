
from agents import Agent
from configration.my_config import model
from data_schema.my_dataoutput import MyDataType 

guardrial_agent = Agent(
    name="Hotel Router Agent",
    instructions="""
    Identify which hotel the user query is about from the known list: 
    Hotel Sannata, Hotel Paradise, Hotel BlueMoon.
    
    If no specific hotel is mentioned, mark hotel_name as "unknown".
    """,
    model=model,
    output_type=MyDataType
)
