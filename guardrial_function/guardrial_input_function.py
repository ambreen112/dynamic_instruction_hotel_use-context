from agents import input_guardrail, RunContextWrapper, GuardrailFunctionOutput, Runner
from my_agent.guardrial_agent import guardrial_agent
from data_schema.hotels import hotels_data

@input_guardrail
async def guardrial_input_function(ctx: RunContextWrapper, agent, input):
    result = await Runner.run(guardrial_agent, input=input, context=ctx.context)

    hotel_name = result.final_output.hotel_name

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=(hotel_name == "unknown" or hotel_name not in hotels_data)
    )
