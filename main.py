from agents import Runner, set_tracing_disabled, InputGuardrailTripwireTriggered
from my_agent.guardrial_agent import guardrial_agent
from my_agent.hotel_agent import create_hotel_agent
from data_schema.hotels import hotels_data

set_tracing_disabled(True)

user_query = "How many rooms available in Hotel Paradise and tell me owner name of it"


try:
    # Step 1: Detect hotel
    res = Runner.run_sync(starting_agent=guardrial_agent, input=user_query)
    hotel_name = res.final_output.hotel_name

    if hotel_name in hotels_data:
        # Step 2: Route to that hotel's agent
        hotel_agent = create_hotel_agent(hotel_name)
        res = Runner.run_sync(starting_agent=hotel_agent, input=user_query)
        print(res.final_output)
    else:
        print("Sorry, I couldn't identify which hotel you're asking about.")

except InputGuardrailTripwireTriggered as e:
    print(e)
