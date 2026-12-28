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

for i in range(100):
    connectivity = True
    density = 'medium'

    if i%3==0:
        density = 'low'
    if i%3==1:
        density = 'medium'
    if i%3==2:
        density = 'high'


    if i<75:
        connectivity = True
    else:
        connectivity = False


    G, start, nodes = graph_generator.generate(connectivity, density)

    prompt = prompt_builder.prompt_to_few_shot(G, start)
    response = dijkstra_model_interface.io(prompt)

    valid_json = 0
    distance_acc = 0
    path_acc = 0
    visit_acc = 0
    overall_acc = 0
    
    try:
        data = response_parser.format_output(response)
        valid_json = 1
    
        try:
            distance_acc = evaluation.distance_accuracy(G, data, start)
        except ValueError:
            pass
    
        try:
            path_acc = evaluation.final_path_accuracy(G, data, start)
        except ValueError:
            pass
    
        try:
            visit_acc = evaluation.visitation_order_accuracy(G, data, start)
        except ValueError:
            pass
    
        try:
            overall_acc = evaluation.overall_accuracy(G, data, start)
        except ValueError:
            pass
    
    except (ValueError, json.JSONDecodeError):
        pass  

    with open("results.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            i+1,
            G.number_of_nodes(),
            G.number_of_edges(),
            "few_shot",
            valid_json,
            distance_acc,
            path_acc,
            visit_acc,
            overall_acc
        ])

    print(f"Completed test {i+1}/100")
