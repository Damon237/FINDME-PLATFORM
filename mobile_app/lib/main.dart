import 'package:flutter/material.dart';
import 'services/auth_service.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Auth Demo',
      home: const AuthScreen(),
    );
  }
}

class AuthScreen extends StatefulWidget {
  const AuthScreen({super.key});

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> {
  final emailController = TextEditingController();
  final passwordController = TextEditingController();
  final authService = AuthService();
  String message = "";

  void handleRegister() async {
    bool success = await authService.register(
      emailController.text,
      passwordController.text,
    );
    setState(() {
      message = success ? "✅ Registered!" : "❌ Failed";
    });
  }

  void handleLogin() async {
    final token = await authService.login(
      emailController.text,
      passwordController.text,
    );
    setState(() {
      message = token != null ? "✅ Token: $token" : "❌ Login failed";
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Auth Demo")),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          children: [
            TextField(controller: emailController, decoration: const InputDecoration(labelText: "Email")),
            TextField(controller: passwordController, obscureText: true, decoration: const InputDecoration(labelText: "Password")),
            const SizedBox(height: 20),
            ElevatedButton(onPressed: handleRegister, child: const Text("Register")),
            ElevatedButton(onPressed: handleLogin, child: const Text("Login")),
            const SizedBox(height: 20),
            Text(message),
          ],
        ),
      ),
    );
  }
}

