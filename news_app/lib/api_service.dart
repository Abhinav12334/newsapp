import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
  // For Android Emulator (most common case):
  final String baseUrl = 'http://10.0.2.2:8000';
  
  // For iOS Simulator:
  // final String baseUrl = 'http://127.0.0.1:8000';
  
  // For Physical Device (replace XXX with your computer's actual IP):
  // final String baseUrl = 'http://192.168.1.XXX:8000';

  Future<List<dynamic>> fetchNews() async {
    try {
      print('Fetching news from: $baseUrl/news/');
      
      final response = await http.get(
        Uri.parse('$baseUrl/news/'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(Duration(seconds: 10));
      
      print('Response status: ${response.statusCode}');
      print('Response body: ${response.body}');
      
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        print('Successfully parsed ${data.length} news items');
        return data;
      } else if (response.statusCode == 405) {
        throw Exception('Method Not Allowed - Check if you are using GET for /news/');
      } else {
        throw Exception('Failed to load news: Status ${response.statusCode}\nBody: ${response.body}');
      }
    } catch (e) {
      print('Error fetching news: $e');
      throw Exception('Network error: $e');
    }
  }

  Future<Map<String, dynamic>> importPdf(String title) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/import-pdf/'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'title': title}),
      ).timeout(Duration(seconds: 30));
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to import PDF: ${response.body}');
      }
    } catch (e) {
      throw Exception('Network error: $e');
    }
  }

  // Test connection method
  Future<bool> testConnection() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(Duration(seconds: 5));
      
      return response.statusCode == 200;
    } catch (e) {
      print('Connection test failed: $e');
      return false;
    }
  }
}