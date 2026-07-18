# Pseudo-flujo de speculative execution
likely_tools = predict_top_tools(query, k=2)        # clasificador barato
futures = [asyncio.create_task(call(t, args)) for t in likely_tools]

plan = await plan_agent.decide(query)               # mientras tanto
tool_to_use = plan["tool"]
result = await futures[tool_to_use]                 # normalmente ya listo