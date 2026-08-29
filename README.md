\# Route Optimization System



A web-based route optimization system that uses a \*\*Genetic Algorithm\*\* to determine an efficient delivery route from a starting location through multiple delivery addresses.



\## Features



\* Accepts a starting address and multiple delivery addresses

\* Converts addresses into geographical coordinates using geocoding

\* Uses a Genetic Algorithm to optimize the delivery sequence

\* Calculates the total route distance

\* Generates an interactive map using Folium

\* Displays the optimized route through a Flask web application



\## Technologies Used



\* \*\*Python\*\*

\* \*\*Flask\*\* – Backend web framework

\* \*\*NumPy\*\* – Distance and numerical calculations

\* \*\*Geopy\*\* – Address geocoding

\* \*\*Folium\*\* – Interactive route visualization

\* \*\*Genetic Algorithm\*\* – Route optimization



\## How It Works



1\. The user enters a starting address and delivery addresses.

2\. The application uses \*\*Geopy/Nominatim\*\* to convert addresses into latitude and longitude.

3\. A \*\*cost matrix\*\* is created based on the geographical distance between locations.

4\. The Genetic Algorithm generates different possible delivery routes.

5\. Routes are evaluated based on their total distance.

6\. Selection, crossover, and mutation are applied over multiple generations.

7\. The best-performing route is selected.

8\. Folium generates an interactive map showing the optimized route.



\## Genetic Algorithm



The optimization process uses:



\* Population size: \*\*100\*\*

\* Generations: \*\*50\*\*

\* Mutation rate: \*\*0.5\*\*

\* Tournament selection

\* Crossover

\* Mutation



The starting location is kept fixed while the delivery locations are optimized.



\## Project Structure



```text

Route optimisation Systsem/

│

├── templates/

│   └── index.html

│

├── backend.py

├── requirements.txt

├── user\_input\_genetic\_route\_map.html

└── README.md

```



\## Installation



Clone the repository:



```bash

git clone <repository-url>

cd Route-Optimization-System

```



Install the required dependencies:



```bash

pip install -r requirements.txt

```



\## Running the Application



Start the Flask application:



```bash

python backend.py

```



Then open the local URL shown in the terminal, typically:



```text

http://127.0.0.1:5000/

```



\## API Endpoint



\### POST `/optimize`



The frontend sends the starting location and delivery addresses to the Flask backend.



Example request:



```json

{

&#x20;   "start": "Hyderabad",

&#x20;   "deliveries": \[

&#x20;       "Secunderabad",

&#x20;       "Gachibowli",

&#x20;       "Kukatpally"

&#x20;   ]

}

```



The backend returns:



\* Optimized route

\* Total distance

\* Interactive map HTML



\## Future Improvements



\* Use road-network distance instead of Euclidean distance

\* Add real-time traffic information

\* Support multiple delivery vehicles

\* Add delivery time windows

\* Improve optimization using advanced routing algorithms

\* Deploy the application to a cloud platform



\## Author



\*\*Sugamya Patkari\*\*



