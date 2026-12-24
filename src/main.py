import graph_generator
import dijkstra
import prompt_builder
import response_parser
import evaluation
import dijkstra_model_interface
import csv
import json

with open("results.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "test_id",
        "graph_size",
        "edge_count",
        "prompt_type",
        "valid_json",
        "distance_accuracy",
        "path_accuracy",
        "visitation_accuracy",
        "overall_accuracy"
    ])

for i in range(10):
    connectivity = True
    density = 'low'


    if i<75:
        connectivity = True
    else:
        connectivity = False

    if i%3==0:
        density = 'low'
    if i%3==1:
        density = 'medium'
    if i%3==2:
        density = 'high'


    G, start, nodes = graph_generator.generate(connectivity, density)

    print(G.edges(data=True))

    prompt = prompt_builder.prompt_to_zero_shot(G, start)
    response = dijkstra_model_interface.io(prompt)

    c=0

    try:
        data = response_parser.format_output(response)
    except(ValueError, json.JSONDecodeError):
        c=1    

    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if c==0:
            writer.writerow([i+1, len(list(G.nodes)), G.number_of_edges(), "zero_shot", 1, evaluation.distance_accuracy(G, data, start), evaluation.final_path_accuracy(G, data, start), evaluation.visitation_order_accuracy(G, data, start), evaluation.overall_accuracy(G, data, start)])
        else:
            writer.writerow([i+1, len(list(G.nodes)), G.number_of_edges(), "zero_shot", 0, 0, 0, 0, 0])

    print(f"Completed test {i+1}/100")
