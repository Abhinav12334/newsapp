import 'dart:convert';
import 'dart:io';
import 'package:http/http.dart' as http;
import 'package:flutter/foundation.dart';

class ApiService {
  // Use different URLs for different environments
  String get baseUrl {
    if (kDebugMode) {
      // For Android emulator
      if (Platform.isAndroid) {
        return 'http://10.212.247.218:8000';
      }
      // For iOS simulator
      else if (Platform.isIOS) {
        return 'http://localhost:8000';
      }
      // For web/desktop
      else {
        return 'http://localhost:8000';
      }
    } else {
      // For production, use your actual server URL
      return 'https://your-production-server.com';
    }
  }

  Future<List<dynamic>> fetchNews() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/news/'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(const Duration(seconds: 10));
      
      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to load news: ${response.statusCode}');
      }
    } catch (e) {
      debugPrint('Fetch news error: $e');
      throw Exception('Network error: $e');
    }
  }

  Future<bool> testConnection() async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/'),
      ).timeout(const Duration(seconds: 5));
      
      return response.statusCode == 200;
    } catch (e) {
      debugPrint('Connection error: $e');
      return false;
    }
  }

  Future<Map<String, dynamic>> importPdf(String title) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/import-pdf/'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({"title": title}),
      ).timeout(const Duration(seconds: 30));

      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to import PDF: ${response.statusCode}');
      }
    } catch (e) {
      debugPrint('Import PDF error: $e');
      throw Exception('Import error: $e');
    }
  }

  Future<Map<String, dynamic>> getNewsDetails(int id) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/news/$id'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(const Duration(seconds: 10));

      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        throw Exception('Failed to load news details: ${response.statusCode}');
      }
    } catch (e) {
      debugPrint('Get news details error: $e');
      throw Exception('Network error: $e');
    }
  }
}