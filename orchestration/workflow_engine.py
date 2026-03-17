def run_pipeline(user_goal, planner, coordinator, critic, memory):
    # This is a placeholder for Week 2/3.
    # It demonstrates the intended structure once all agents are present.
    
    tasks = planner.decompose(user_goal)
    results = []
    
    for task in tasks:
        agent = coordinator.assign(task)
        result = agent.act(task, memory)
        review = critic.evaluate(result)
        
        if not review.passed:
            result = agent.refine(review)
            
        results.append(result)
        
    return coordinator.aggregate(results)
