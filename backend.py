from flask import Flask, render_template, request, jsonify
import random
import numpy as np
import folium
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut

app = Flask(__name__)

# -------------------------------
#  Genetic Algorithm Function
# -------------------------------
def run_genetic_optimizer(start_address, delivery_addresses):
    addresses = [start_address] + delivery_addresses

    # Step 1: Geocode addresses
    geolocator = Nominatim(user_agent="route_optimizer")

    def geocode_address(address):
        try:
            location = geolocator.geocode(address)
            return (location.latitude, location.longitude) if location else None
        except GeocoderTimedOut:
            return geocode_address(address)

    locations = [geocode_address(addr) for addr in addresses]
    locations = [loc for loc in locations if loc is not None]

    if len(locations) < 2:
        raise ValueError("Unable to fetch valid coordinates")

    customers = [f"K{i+1}" for i in range(len(locations))]

    # Step 2: Cost Matrix (Euclidean Distance)
    cost_matrix = np.array([
        [np.linalg.norm(np.array(locations[i]) - np.array(locations[j]))
         for j in range(len(customers))]
        for i in range(len(customers))
    ])

    # Step 3: Genetic Algorithm Parameters
    population_size = 100
    generations = 50
    mutation_rate = 0.5
    tournament_size = 5

    def generate_individual():
        return [customers[0]] + random.sample(customers[1:], len(customers) - 1)

    def evaluate_fitness(individual):
        return sum(
            cost_matrix[customers.index(individual[i])][customers.index(individual[i + 1])]
            for i in range(len(individual) - 1)
        )

    def tournament_selection(population):
        return min(random.sample(population, tournament_size), key=evaluate_fitness)

    def crossover(p1, p2):
        fixed = p1[0]
        rest1 = p1[1:]
        rest2 = [x for x in p2 if x != fixed]
        point = random.randint(1, len(rest1) - 1)
        return [fixed] + rest1[:point] + [x for x in rest2 if x not in rest1[:point]]

    def mutate(ind):
        fixed = ind[0]
        rest = ind[1:]
        i, j = random.sample(range(len(rest)), 2)
        rest[i], rest[j] = rest[j], rest[i]
        return [fixed] + rest

    def genetic_algorithm():
        population = [generate_individual() for _ in range(population_size)]
        for _ in range(generations):
            new_pop = [tournament_selection(population) for _ in range(population_size)]
            for i in range(0, population_size, 2):
                if i + 1 < population_size:
                    new_pop[i] = crossover(new_pop[i], new_pop[i + 1])
                    new_pop[i + 1] = crossover(new_pop[i + 1], new_pop[i])
            population = [
                mutate(ind) if random.random() < mutation_rate else ind
                for ind in new_pop
            ]
        best = min(population, key=evaluate_fitness)
        return best, evaluate_fitness(best)

    # Run GA
    best_route, best_cost = genetic_algorithm()

    # Step 4: Create Folium Map (IN-MEMORY)
    m = folium.Map(location=locations[0], zoom_start=12)
    route_indices = [customers.index(c) for c in best_route]

    for i, idx in enumerate(route_indices):
        folium.Marker(
            locations[idx],
            popup="Start" if i == 0 else f"Stop {i}",
            icon=folium.Icon(color="green" if i == 0 else "blue")
        ).add_to(m)

    folium.PolyLine(
        [locations[i] for i in route_indices],
        color="red", weight=2.5
    ).add_to(m)

    map_html = m._repr_html_()

    return {
        "optimized_route": [addresses[i] for i in route_indices],
        "total_distance": round(best_cost, 2),
        "map_html": map_html
    }


# -------------------------------
#  Flask Routes
# -------------------------------
@app.route('/')
def index():
    return render_template("index.html")

@app.route('/optimize', methods=['POST'])
def optimize():
    data = request.get_json()
    result = run_genetic_optimizer(data['start'], data['deliveries'])
    return jsonify(result)


# -------------------------------
#  Run App
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)
