import java.io.FileWriter;
import java.io.FileReader;
import java.io.BufferedReader;
import java.io.IOException;
 
public class exp13 {
    public static void main(String[] args) {
        String fileName = "data.txt";
 
        // Write to file
        try (FileWriter fw = new FileWriter(fileName)) {
            fw.write("Hello File Handling\nSecond line");
        } catch (IOException e) {
            System.out.println("Write error: " + e.getMessage());
        }
 
        // Read from file
        try (BufferedReader br = new BufferedReader(new FileReader(fileName))) {
            String line;
            while ((line = br.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException e) {
            System.out.println("Read error: " + e.getMessage());
        }
    }
}
 