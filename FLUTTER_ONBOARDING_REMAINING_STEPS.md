# 🚀 Onboarding Flow - Remaining Steps

**Continuation of FLUTTER_ONBOARDING_FLOW.md**

This file contains the remaining onboarding step implementations:
- Consent Step (reuses ConsentScreen)
- Profile Step
- Family Contacts Step
- Tutorial Step
- Completion Step

---

## Step 4.3: Consent Step

Create `frontend/lib/screens/onboarding/consent_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../consent/consent_screen.dart';

class ConsentStep extends StatelessWidget {
  final String userId;
  final VoidCallback onNext;
  final VoidCallback onBack;
  
  const ConsentStep({
    Key? key,
    required this.userId,
    required this.onNext,
    required this.onBack,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    // Reuse the ConsentScreen we already built
    return ConsentScreen(
      userId: userId,
      onComplete: onNext,
    );
  }
}
\`\`\`

---

## Step 4.4: Profile Step

Create `frontend/lib/screens/onboarding/profile_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class ProfileStep extends StatefulWidget {
  final Function(Map<String, dynamic>) onNext;
  final VoidCallback onBack;
  
  const ProfileStep({
    Key? key,
    required this.onNext,
    required this.onBack,
  }) : super(key: key);
  
  @override
  State<ProfileStep> createState() => _ProfileStepState();
}

class _ProfileStepState extends State<ProfileStep> {
  final _formKey = GlobalKey<FormState>();
  final _nameController = TextEditingController();
  final _ageController = TextEditingController();
  final _phoneController = TextEditingController();
  
  @override
  void dispose() {
    _nameController.dispose();
    _ageController.dispose();
    _phoneController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(24.0),
      child: Form(
        key: _formKey,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Tell Us About You',
              style: TextStyle(
                fontSize: 32,
                fontWeight: FontWeight.bold,
                color: ElderlyFriendlyTheme.primaryColor,
              ),
            ),
            
            const SizedBox(height: 16),
            
            const Text(
              'This helps us personalize your experience',
              style: TextStyle(
                fontSize: 20,
                height: 1.5,
              ),
            ),
            
            const SizedBox(height: 32),
            
            Expanded(
              child: SingleChildScrollView(
                child: Column(
                  children: [
                    // Name Field
                    TextFormField(
                      controller: _nameController,
                      style: const TextStyle(fontSize: 20),
                      decoration: InputDecoration(
                        labelText: 'Full Name',
                        labelStyle: const TextStyle(fontSize: 20),
                        hintText: 'Enter your name',
                        hintStyle: TextStyle(
                          fontSize: 18,
                          color: Colors.grey.shade400,
                        ),
                        prefixIcon: const Icon(Icons.person, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide: const BorderSide(width: 2),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return 'Please enter your name';
                        }
                        return null;
                      },
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // Age Field
                    TextFormField(
                      controller: _ageController,
                      style: const TextStyle(fontSize: 20),
                      keyboardType: TextInputType.number,
                      decoration: InputDecoration(
                        labelText: 'Age',
                        labelStyle: const TextStyle(fontSize: 20),
                        hintText: 'Enter your age',
                        hintStyle: TextStyle(
                          fontSize: 18,
                          color: Colors.grey.shade400,
                        ),
                        prefixIcon: const Icon(Icons.cake, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide: const BorderSide(width: 2),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return 'Please enter your age';
                        }
                        final age = int.tryParse(value);
                        if (age == null || age < 1 || age > 120) {
                          return 'Please enter a valid age';
                        }
                        return null;
                      },
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // Phone Field
                    TextFormField(
                      controller: _phoneController,
                      style: const TextStyle(fontSize: 20),
                      keyboardType: TextInputType.phone,
                      decoration: InputDecoration(
                        labelText: 'Phone Number',
                        labelStyle: const TextStyle(fontSize: 20),
                        hintText: '+91-XXXXX-XXXXX',
                        hintStyle: TextStyle(
                          fontSize: 18,
                          color: Colors.grey.shade400,
                        ),
                        prefixIcon: const Icon(Icons.phone, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                          borderSide: const BorderSide(width: 2),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                      validator: (value) {
                        if (value == null || value.isEmpty) {
                          return 'Please enter your phone number';
                        }
                        return null;
                      },
                    ),
                  ],
                ),
              ),
            ),
            
            const SizedBox(height: 24),
            
            // Navigation Buttons
            Row(
              children: [
                Expanded(
                  child: OutlinedButton(
                    onPressed: widget.onBack,
                    style: OutlinedButton.styleFrom(
                      padding: const EdgeInsets.symmetric(vertical: 20),
                      side: const BorderSide(
                        color: ElderlyFriendlyTheme.primaryColor,
                        width: 2,
                      ),
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12),
                      ),
                    ),
                    child: const Text(
                      'Back',
                      style: TextStyle(
                        fontSize: 22,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                ),
                const SizedBox(width: 16),
                Expanded(
                  flex: 2,
                  child: ElevatedButton(
                    onPressed: _handleNext,
                    style: ElevatedButton.styleFrom(
                      backgroundColor: ElderlyFriendlyTheme.primaryColor,
                      padding: const EdgeInsets.symmetric(vertical: 20),
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(12),
                      ),
                    ),
                    child: const Text(
                      'Continue',
                      style: TextStyle(
                        fontSize: 22,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
  
  void _handleNext() {
    if (_formKey.currentState!.validate()) {
      widget.onNext({
        'name': _nameController.text,
        'age': int.parse(_ageController.text),
        'phone': _phoneController.text,
      });
    }
  }
}
\`\`\`

---

## Step 4.5: Family Contacts Step

Create `frontend/lib/screens/onboarding/family_contacts_step.dart`:

\`\`\`dart
import 'package:flutter/material.dart';
import '../../core/theme/elderly_friendly_theme.dart';

class FamilyContactsStep extends StatefulWidget {
  final String userId;
  final VoidCallback onNext;
  final VoidCallback onSkip;
  final VoidCallback onBack;
  
  const FamilyContactsStep({
    Key? key,
    required this.userId,
    required this.onNext,
    required this.onSkip,
    required this.onBack,
  }) : super(key: key);
  
  @override
  State<FamilyContactsStep> createState() => _FamilyContactsStepState();
}

class _FamilyContactsStepState extends State<FamilyContactsStep> {
  final _formKey = GlobalKey<FormState>();
  final _nameController = TextEditingController();
  final _phoneController = TextEditingController();
  String _relationship = 'Daughter';
  
  final List<String> _relationships = [
    'Spouse',
    'Son',
    'Daughter',
    'Doctor',
    'Caregiver',
    'Friend',
  ];
  
  @override
  void dispose() {
    _nameController.dispose();
    _phoneController.dispose();
    super.dispose();
  }
  
  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(24.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'Add Emergency Contact',
            style: TextStyle(
              fontSize: 32,
              fontWeight: FontWeight.bold,
              color: ElderlyFriendlyTheme.primaryColor,
            ),
          ),
          
          const SizedBox(height: 16),
          
          const Text(
            'Optional: Add a family member who will be notified if you miss medications',
            style: TextStyle(
              fontSize: 20,
              height: 1.5,
            ),
          ),
          
          const SizedBox(height: 32),
          
          Expanded(
            child: Form(
              key: _formKey,
              child: SingleChildScrollView(
                child: Column(
                  children: [
                    // Name Field
                    TextFormField(
                      controller: _nameController,
                      style: const TextStyle(fontSize: 20),
                      decoration: InputDecoration(
                        labelText: 'Contact Name',
                        labelStyle: const TextStyle(fontSize: 20),
                        hintText: 'Enter name',
                        prefixIcon: const Icon(Icons.person, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // Relationship Dropdown
                    DropdownButtonFormField<String>(
                      value: _relationship,
                      style: const TextStyle(fontSize: 20, color: Colors.black),
                      decoration: InputDecoration(
                        labelText: 'Relationship',
                        labelStyle: const TextStyle(fontSize: 20),
                        prefixIcon: const Icon(Icons.family_restroom, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                      items: _relationships.map((String value) {
                        return DropdownMenuItem<String>(
                          value: value,
                          child: Text(value),
                        );
                      }).toList(),
                      onChanged: (String? newValue) {
                        setState(() {
                          _relationship = newValue!;
                        });
                      },
                    ),
                    
                    const SizedBox(height: 24),
                    
                    // Phone Field
                    TextFormField(
                      controller: _phoneController,
                      style: const TextStyle(fontSize: 20),
                      keyboardType: TextInputType.phone,
                      decoration: InputDecation(
                        labelText: 'Phone Number',
                        labelStyle: const TextStyle(fontSize: 20),
                        hintText: '+91-XXXXX-XXXXX',
                        prefixIcon: const Icon(Icons.phone, size: 32),
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(12),
                        ),
                        contentPadding: const EdgeInsets.all(20),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          
          const SizedBox(height: 24),
          
          // Navigation Buttons
          Row(
            children: [
              Expanded(
                child: OutlinedButton(
                  onPressed: widget.onBack,
                  style: OutlinedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    side: const BorderSide(
                      color: ElderlyFriendlyTheme.primaryColor,
                      width: 2,
                    ),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: const Text(
                    'Back',
                    style: TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 16),
              Expanded(
                child: TextButton(
                  onPressed: widget.onSkip,
                  child: const Text(
                    'Skip',
                    style: TextStyle(
                      fontSize: 20,
                      color: Colors.grey,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 16),
              Expanded(
                flex: 2,
                child: ElevatedButton(
                  onPressed: widget.onNext,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: ElderlyFriendlyTheme.primaryColor,
                    padding: const EdgeInsets.symmetric(vertical: 20),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12),
                    ),
                  ),
                  child: const Text(
                    'Add Contact',
                    style: TextStyle(
                      fontSize: 22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
\`\`\`

**Continue to next file for Tutorial and Completion steps...**
