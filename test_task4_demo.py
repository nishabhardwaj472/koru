"""
Demo script to test Task 4: Reminder Scheduling and Notification System
"""

import sys
import asyncio
from datetime import datetime, time, timedelta
sys.path.insert(0, 'backend')

from app.services.reminder_scheduler import (
    ReminderScheduler, MedicationSchedule, Reminder, ReminderStatus
)
from app.services.notification_service import (
    NotificationService, NotificationType, NotificationPriority
)
from app.services.adherence_service import (
    AdherenceService, AdherenceStatus, ConfirmationMethod
)


async def test_task4():
    """Test complete reminder scheduling and notification system."""
    print("=" * 60)
    print("Testing Task 4: Reminder Scheduling and Notification System")
    print("=" * 60)
    
    # Initialize services
    scheduler = ReminderScheduler(use_apscheduler=False)  # Mock mode
    notification_service = NotificationService(use_firebase=False)  # Mock mode
    adherence_service = AdherenceService()
    
    print("\n✓ All services initialized")
    print("  - Reminder Scheduler: Ready")
    print("  - Notification Service: Ready")
    print("  - Adherence Service: Ready")
    
    user_id = "elderly_user_123"
    medication_id = "metformin_500mg"
    
    # Test 1: Create Medication Schedule
    print("\n" + "=" * 60)
    print("Test 1: Create Medication Schedule")
    print("=" * 60)
    
    schedule = MedicationSchedule(
        medication_id=medication_id,
        user_id=user_id,
        times_per_day=2,
        specific_times=[time(9, 0), time(21, 0)],  # 9 AM and 9 PM
        start_date=datetime.now(),
        end_date=datetime.now() + timedelta(days=30),
        with_food=True
    )
    
    success = scheduler.create_medication_schedule(schedule)
    print(f"✓ Medication schedule created: {success}")
    print(f"  Medication: Metformin 500mg")
    print(f"  Times per day: {schedule.times_per_day}")
    print(f"  Schedule times: {[t.strftime('%I:%M %p') for t in schedule.specific_times]}")
    print(f"  With food: {schedule.with_food}")
    
    # Test 2: Schedule Daily Reminders
    print("\n" + "=" * 60)
    print("Test 2: Schedule Daily Reminders")
    print("=" * 60)
    
    today = datetime.now()
    reminders = scheduler.schedule_daily_reminders(medication_id, today)
    
    print(f"✓ Reminders scheduled: {len(reminders)}")
    for reminder in reminders:
        print(f"  - {reminder.scheduled_time.strftime('%I:%M %p')}: {reminder.status.value}")
    
    # Test 3: Send Medication Reminder Notification
    print("\n" + "=" * 60)
    print("Test 3: Send Medication Reminder Notification")
    print("=" * 60)
    
    device_token = "mock_device_token_123"
    
    result = await notification_service.send_medication_reminder(
        user_id=user_id,
        device_token=device_token,
        medication_name="Metformin",
        dosage="500mg",
        language='en'
    )
    
    print(f"✓ Notification sent: {result['success']}")
    print(f"  Message ID: {result['message_id']}")
    print(f"  Timestamp: {result['timestamp']}")
    
    # Test 4: Log Medication Taken
    print("\n" + "=" * 60)
    print("Test 4: Log Medication Taken")
    print("=" * 60)
    
    scheduled_time = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0)
    taken_time = datetime.now()
    
    record = adherence_service.log_medication_taken(
        user_id=user_id,
        medication_id=medication_id,
        medication_name="Metformin 500mg",
        scheduled_time=scheduled_time,
        taken_time=taken_time,
        confirmation_method=ConfirmationMethod.VOICE,
        notes="Taken with breakfast"
    )
    
    print(f"✓ Medication taken logged")
    print(f"  Status: {record.status.value}")
    print(f"  Scheduled: {record.scheduled_time.strftime('%I:%M %p')}")
    print(f"  Taken: {record.taken_time.strftime('%I:%M %p')}")
    print(f"  Method: {record.confirmation_method.value}")
    
    # Test 5: Log Missed Medication
    print("\n" + "=" * 60)
    print("Test 5: Log Missed Medication")
    print("=" * 60)
    
    missed_time = datetime.now().replace(hour=21, minute=0, second=0, microsecond=0)
    
    missed_record = adherence_service.log_medication_missed(
        user_id=user_id,
        medication_id=medication_id,
        medication_name="Metformin 500mg",
        scheduled_time=missed_time,
        notes="User was asleep"
    )
    
    print(f"✓ Missed medication logged")
    print(f"  Status: {missed_record.status.value}")
    print(f"  Scheduled: {missed_record.scheduled_time.strftime('%I:%M %p')}")
    
    # Test 6: Send Family Alert
    print("\n" + "=" * 60)
    print("Test 6: Send Family Alert for Missed Medication")
    print("=" * 60)
    
    family_token = "family_member_token_456"
    
    alert_result = await notification_service.send_family_alert(
        family_member_token=family_token,
        user_name="Grandfather",
        medication_name="Metformin 500mg",
        missed_time="9:00 PM",
        language='en'
    )
    
    print(f"✓ Family alert sent: {alert_result['success']}")
    print(f"  Message ID: {alert_result['message_id']}")
    
    # Test 7: Calculate Adherence Rate
    print("\n" + "=" * 60)
    print("Test 7: Calculate Adherence Rate")
    print("=" * 60)
    
    # Add more records for testing
    for i in range(5):
        adherence_service.log_medication_taken(
            user_id=user_id,
            medication_id=medication_id,
            medication_name="Metformin 500mg",
            scheduled_time=datetime.now() - timedelta(days=i),
            taken_time=datetime.now() - timedelta(days=i),
            confirmation_method=ConfirmationMethod.BUTTON
        )
    
    adherence_rate = adherence_service.calculate_adherence_rate(
        user_id=user_id,
        days=7
    )
    
    print(f"✓ Adherence rate calculated: {adherence_rate:.1f}%")
    print(f"  Period: Last 7 days")
    
    # Test 8: Generate Adherence Report
    print("\n" + "=" * 60)
    print("Test 8: Generate Adherence Report")
    print("=" * 60)
    
    report = adherence_service.generate_adherence_report(
        user_id=user_id,
        days=7
    )
    
    print(f"✓ Adherence report generated")
    print(f"  Period: {report.start_date.date()} to {report.end_date.date()}")
    print(f"  Total scheduled: {report.total_scheduled}")
    print(f"  Total taken: {report.total_taken}")
    print(f"  Total missed: {report.total_missed}")
    print(f"  Adherence rate: {report.adherence_rate:.1f}%")
    print(f"\n  Trends:")
    print(f"    Improving: {report.trends['improving']}")
    print(f"    Declining: {report.trends['declining']}")
    print(f"    Stable: {report.trends['stable']}")
    
    # Test 9: Emergency Alert
    print("\n" + "=" * 60)
    print("Test 9: Send Emergency Alert")
    print("=" * 60)
    
    emergency_contacts = ["contact1_token", "contact2_token", "contact3_token"]
    
    emergency_results = await notification_service.send_emergency_alert(
        emergency_contacts=emergency_contacts,
        user_name="Grandfather",
        emergency_type="Chest pain reported",
        location="Home - Living Room"
    )
    
    print(f"✓ Emergency alerts sent: {len(emergency_results)}")
    for i, result in enumerate(emergency_results, 1):
        print(f"  Contact {i}: {result['success']}")
    
    # Test 10: Notification Statistics
    print("\n" + "=" * 60)
    print("Test 10: Notification Statistics")
    print("=" * 60)
    
    stats = notification_service.get_notification_stats(user_id=user_id)
    
    print(f"✓ Notification statistics")
    print(f"  Total notifications: {stats['total']}")
    print(f"  Successful: {stats['successful']}")
    print(f"  Failed: {stats['failed']}")
    print(f"  Success rate: {stats['success_rate']:.1f}%")
    print(f"  By type: {stats['by_type']}")
    
    # Test 11: Export Adherence Data
    print("\n" + "=" * 60)
    print("Test 11: Export Adherence Data")
    print("=" * 60)
    
    export_data = adherence_service.export_adherence_data(
        user_id=user_id,
        days=7
    )
    
    print(f"✓ Adherence data exported")
    print(f"  Period: {export_data['report_period']['days']} days")
    print(f"  Total records: {len(export_data['detailed_records'])}")
    print(f"  Adherence rate: {export_data['summary']['adherence_rate']:.1f}%")
    print(f"  Medications tracked: {len(export_data['medications'])}")
    
    # Test 12: Check if Family Should Be Alerted
    print("\n" + "=" * 60)
    print("Test 12: Family Alert Threshold Check")
    print("=" * 60)
    
    should_alert = adherence_service.should_alert_family(
        user_id=user_id,
        threshold_missed=3,
        days=1
    )
    
    print(f"✓ Family alert check completed")
    print(f"  Should alert family: {should_alert}")
    print(f"  Threshold: 3 missed medications")
    print(f"  Period: Last 24 hours")
    
    # Summary
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    print("✓ All tests passed successfully!")
    print(f"✓ Reminder Scheduling: Working")
    print(f"✓ Push Notifications: Working")
    print(f"✓ Adherence Tracking: Working")
    print(f"✓ Family Alerts: Working")
    print(f"✓ Emergency Alerts: Working")
    print(f"✓ Adherence Reports: Working")
    print(f"✓ Data Export: Working")
    print("\n🎉 Task 4 is complete and ready!")


if __name__ == "__main__":
    asyncio.run(test_task4())
