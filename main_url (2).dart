import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() => runApp(const MyApp());

class MyApp extends StatelessWidget {
  const MyApp({super.key});
  @override
  Widget build(BuildContext context) => const MaterialApp(
        debugShowCheckedModeBanner: false,
        home: InputScreen(),
      );
}

// Screen 1: type a website link and send it to the model
class InputScreen extends StatefulWidget {
  const InputScreen({super.key});
  @override
  State<InputScreen> createState() => _InputScreenState();
}

class _InputScreenState extends State<InputScreen> {
  final controller = TextEditingController();
  bool loading = false;

  Future<void> check() async {
    final url = controller.text.trim();
    if (url.isEmpty) return;
    setState(() => loading = true);
    String result;
    try {
      final r = await http.post(
        Uri.parse("http://127.0.0.1:5000/predict"),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode({"url": url}),
      );
      result = jsonDecode(r.body)["result"];
    } catch (e) {
      result = "Error: $e";
    }
    setState(() => loading = false);
    if (!mounted) return;
    Navigator.push(context,
        MaterialPageRoute(builder: (_) => ResultScreen(url, result)));
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Phishing Detector")),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [
            const Text("Paste a website link to check it",
                style: TextStyle(fontSize: 18)),
            const SizedBox(height: 16),
            TextField(
              controller: controller,
              decoration: const InputDecoration(
                  border: OutlineInputBorder(), labelText: "Website URL"),
            ),
            const SizedBox(height: 16),
            ElevatedButton(
              onPressed: loading ? null : check,
              child: Text(loading ? "Checking..." : "Check website"),
            ),
          ],
        ),
      ),
    );
  }
}

// Screen 2: show the result
class ResultScreen extends StatelessWidget {
  final String url;
  final String result;
  const ResultScreen(this.url, this.result, {super.key});

  @override
  Widget build(BuildContext context) {
    final bad = result == "Phishing";
    return Scaffold(
      appBar: AppBar(title: const Text("Result")),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(bad ? Icons.warning : Icons.check_circle,
                  size: 80, color: bad ? Colors.red : Colors.green),
              const SizedBox(height: 16),
              Text(result, style: const TextStyle(fontSize: 32)),
              const SizedBox(height: 8),
              Text(url, textAlign: TextAlign.center),
              const SizedBox(height: 24),
              ElevatedButton(
                  onPressed: () => Navigator.pop(context),
                  child: const Text("Back")),
            ],
          ),
        ),
      ),
    );
  }
}
