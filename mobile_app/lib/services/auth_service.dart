import 'dart:convert';
import 'package:http/http.dart' as http;

class AuthService {
  final String baseUrl = "http://127.0.0.1:8000/api/users"; 
  // ⚠️ For Android emulator use 10.0.2.2
  // ⚠️ For real phone, replace with your PC local IP (ex: 192.168.x.x:8000)
  // ⚠️ For web/Chrome, just use http://127.0.0.1:8000

  Future<bool> register(String email, String password) async {
    final url = Uri.parse("$baseUrl/register/");
    final response = await http.post(
      url,
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"email": email, "password": password}),
    );
    return response.statusCode == 201;
  }

  Future<String?> login(String email, String password) async {
    final url = Uri.parse("$baseUrl/login/");
    final response = await http.post(
      url,
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"email": email, "password": password}),
    );

    if (response.statusCode == 200) {
      final data = jsonDecode(response.body);
      return data["token"]; // adjust if your view returns "access"
    } else {
      return null;
    }
  }
}
