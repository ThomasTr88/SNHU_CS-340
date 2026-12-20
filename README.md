# SNHU CS-340: Client/Server Development

## Project Overview

Throughout CS 340, I learned how databases and programming can work together to create useful applications. For Projects One and Two, I worked with MongoDB and Python to develop an interactive dashboard for Grazioso Salvare, an organization that helps train rescue dogs. The purpose of the dashboard was to make it easier for users to search animal shelter records and identify dogs that meet different rescue-training requirements.

In Project One, I created a Python CRUD module to connect to MongoDB and manage animal records. In Project Two, I reused that module to build a dashboard with filtering options, an interactive data table, a pie chart, and a geolocation map. Working on these projects helped me better understand how different parts of an application connect and work together.

## 1. How do you write programs that are maintainable, readable, and adaptable?

One thing I have learned from this course is the importance of writing code that is easy to understand and update. When I first started learning programming, I was mainly focused on getting my code to work correctly. However, as I worked on larger assignments, I realized that organizing my code is just as important. Using clear variable names, adding comments, and separating different tasks into functions can make a program easier to read and troubleshoot.

A good example of this was the CRUD Python module I developed in Project One. Instead of writing the MongoDB connection and database commands directly into my dashboard, I could reuse the same module in Project Two. This helped me keep the database operations separate from the dashboard features. When I needed to test a database query or fix an issue, I could focus on that part of the program without changing everything else.

I also learned that reusable code can save time when developing new applications. In the future, I could use a similar CRUD module for projects involving customer information, inventory management, or other databases. I would only need to make changes based on the requirements of the new application rather than starting completely from the beginning.

## 2. How do you approach a problem as a computer scientist?

When approaching a programming problem, I usually begin by reading the requirements carefully and breaking the assignment into smaller steps. This helps me understand what the program is supposed to accomplish before I start writing code. I also try to test each part of the program as I work instead of waiting until everything is finished.

For the Grazioso Salvare project, I first needed to understand how the organization wanted to search for dogs based on their breed, age, and sex. Once I understood these requirements, I created and tested MongoDB queries to make sure they returned the correct animal records. After that, I connected the queries to the dashboard and worked on displaying the results through the table, pie chart, and map.

This assignment was different from some of my earlier programming courses because it required several tools to work together. I was not only writing Python code but also working with MongoDB, Dash, and different visualization tools. I encountered problems along the way, including database authentication errors, incomplete callback functions, and a map that did not display correctly. Instead of changing the entire program, I worked through these problems individually and tested the results after each correction.

This experience helped me understand that problem-solving is an important part of software development. In the future, I would continue reviewing the client's requirements, planning the program in smaller sections, and testing each feature before moving on to the next one. I believe this approach will help me become more confident when working on larger programming projects.

## 3. What do computer scientists do, and why does it matter?

Before taking more computer science courses, I mostly thought of programming as writing code to create software or applications. As I continued learning, I began to understand that computer scientists do more than just write programs. They also study problems, organize information, design systems, and develop solutions that help people and businesses work more effectively.

The Grazioso Salvare project is a good example of how computer science can be useful in a real-world situation. The organization needed a way to search through a large number of animal shelter records to identify dogs that could be suitable for different rescue-training programs. Without a dashboard, users might have to review many records individually, which could take a considerable amount of time.

By creating the dashboard, I was able to organize the information and make it easier to search. Users can select a rescue category and quickly view matching dogs. The pie chart helps them understand the different breeds, while the geolocation map shows where an animal is located.

Working on this project helped me see how programming and databases can turn large amounts of information into something more useful. It also showed me why computer scientists are important to organizations. They help create tools that reduce manual work, improve efficiency, and support better decisions. As I continue studying computer science, I hope to apply what I have learned to develop applications that solve practical problems.

## AI Use Acknowledgment

I used OpenAI ChatGPT to help me understand the project requirements, review Python and MongoDB code, troubleshoot errors, and organize my portfolio reflection. ChatGPT also helped me better understand how the CRUD module, dashboard callbacks, and geolocation map work together. I ran and tested the project in SNHU Codio and reviewed the final code and documentation before adding them to my GitHub portfolio.
