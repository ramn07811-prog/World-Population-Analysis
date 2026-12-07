 Top 10 Countries by Population (2022)

SELECT
    country_territory,
    continent,
    `2022_population`
FROM workspace.population_analysis.world_population
ORDER BY `2022_population` DESC
LIMIT 10;


-- Query 2: Population by Continent (2022)

SELECT
    continent,
    SUM(`2022_population`) AS total_population_2022
FROM workspace.population_analysis.world_population
GROUP BY continent
ORDER BY total_population_2022 DESC;
