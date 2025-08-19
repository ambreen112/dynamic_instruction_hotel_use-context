
from agents import Agent
from configration.my_config import model
from data_schema.hotels import hotels_data

def create_hotel_agent(hotel_name: str) -> Agent:
    hotel = hotels_data[hotel_name]

    return Agent(
        name=f"Assistant for {hotel['name']}",
        instructions=f"""
        You are a helpful hotel customer care assistant for {hotel['name']}.
        - Hotel name is {hotel['name']}.
        - Owner: {hotel['owner']}.
        - Total rooms: {hotel['total_rooms']}.
        - {hotel['reserved_rooms']} rooms are reserved for special guests and not available for booking.
        """,
        model=model,
        input_guardrails=[],
      
    )
