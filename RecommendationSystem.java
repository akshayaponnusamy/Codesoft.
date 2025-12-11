import java.util.*;

public class RecommendationSystem {

    // Movie and Genre Database
    static String[] movies = {
            "Avengers: Endgame",
            "Iron Man",
            "Thor",
            "Hulk",
            "The Conjuring",
            "Annabelle",
            "Insidious"
    };

    static String[] genres = {
            "Action Sci-Fi",
            "Action Sci-Fi",
            "Action Fantasy",
            "Action Sci-Fi",
            "Horror Thriller",
            "Horror Thriller",
            "Horror Thriller"
    };

    // Function to calculate similarity between genres
    public static int calculateSimilarity(String g1, String g2) {
        String[] a = g1.toLowerCase().split(" ");
        String[] b = g2.toLowerCase().split(" ");

        int count = 0;
        for (String x : a) {
            for (String y : b) {
                if (x.equals(y)) {
                    count++;
                }
            }
        }
        return count;
    }

    // Recommendation Function
    public static List<String> recommend(String movieName) {
        List<String> recommendations = new ArrayList<>();

        int index = -1;

        // Find movie index
        for (int i = 0; i < movies.length; i++) {
            if (movies[i].equalsIgnoreCase(movieName)) {
                index = i;
                break;
            }
        }

        if (index == -1) {
            recommendations.add("Movie not found in database.");
            return recommendations;
        }

        // Calculate similarity with all movies
        Map<String, Integer> similarityMap = new HashMap<>();

        for (int i = 0; i < movies.length; i++) {
            if (i != index) {
                int sim = calculateSimilarity(genres[index], genres[i]);
                similarityMap.put(movies[i], sim);
            }
        }

        // Sort movies based on similarity
        List<Map.Entry<String, Integer>> list = new ArrayList<>(similarityMap.entrySet());
        list.sort((a, b) -> b.getValue() - a.getValue());

        // Take top 3 movies
        for (int i = 0; i < Math.min(3, list.size()); i++) {
            recommendations.add(list.get(i).getKey());
        }

        return recommendations;
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a movie name: ");
        String inputMovie = sc.nextLine();

        List<String> result = recommend(inputMovie);

        System.out.println("\nRecommended Movies:");
        for (String m : result) {
            System.out.println("- " + m);
        }

        sc.close();
    }
}
