#!/usr/bin/env python3
"""
🎯 Hacktoberfest 2025 - Achievement Badges Demo

This script demonstrates the Achievement Badges System including:
- Earning badges
- Tracking progress
- Badge notifications
- Badge statistics and categories
"""

import sys
import os
import time
import json
from datetime import datetime

# Include parent directory for notification system
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from Contribute_Checker.notification_system import notification_manager, NotificationType, NotificationPriority

class BadgeSystemDemo:
    """Simplified demo for the Hacktoberfest 2025 badge system."""

    def __init__(self):
        # Pre-defined badges
        self.badges = {
            'first-contribution': {'name': 'First Contribution', 'type': 'milestone', 'requirement': 1},
            'feature-creator': {'name': 'Feature Creator', 'type': 'specialization', 'requirement': 5},
            'documentation-guru': {'name': 'Documentation Guru', 'type': 'specialization', 'requirement': 10},
            'bug-hunter': {'name': 'Bug Hunter', 'type': 'specialization', 'requirement': 3},
            'streak-master': {'name': 'Streak Master', 'type': 'achievement', 'requirement': 5},
            'milestone-achiever': {'name': 'Milestone Achiever', 'type': 'milestone', 'requirement': 4},
        }

        # User progress (demo)
        self.user = {
            'username': 'demo_user',
            'earned_badges': ['first-contribution', 'streak-master'],
            'progress': {
                'contributions': 2,
                'features': 2,
                'documentation': 1,
                'bugs': 3,
                'prs': 3,
                'streak_days': 5,
            }
        }

    def earn_badge(self, badge_id):
        """Simulate earning a badge and creating notification."""
        badge = self.badges[badge_id]
        print(f"\n🎉 Earning Badge: {badge['name']}")

        if badge_id not in self.user['earned_badges']:
            self.user['earned_badges'].append(badge_id)

            # Create notification
            notification_id = notification_manager.create_notification(
                title="🏆 Badge Earned!",
                message=f"Congratulations! You've earned the {badge['name']} badge!",
                notification_type=NotificationType.ACHIEVEMENT,
                priority=NotificationPriority.HIGH,
                username=self.user['username'],
                metadata={'badge_id': badge_id, 'earned_date': datetime.now().isoformat()}
            )

            print(f"🔔 Notification created (ID: {notification_id})")
        else:
            print("✅ Badge already earned")

    def show_progress(self):
        """Show badge progress in a simple format."""
        print("\n📊 Badge Progress:")
        for badge_id, badge in self.badges.items():
            earned = "✅" if badge_id in self.user['earned_badges'] else "🔄"
            print(f"{earned} {badge['name']}")

    def show_statistics(self):
        """Show simple badge statistics."""
        total = len(self.badges)
        earned = len(self.user['earned_badges'])
        completion = (earned / total) * 100
        print(f"\n📈 Badge Stats: {earned}/{total} earned ({completion:.1f}%)")

    def save_demo_data(self, filename="badge_demo_data.json"):
        """Save current demo data to JSON."""
        data = {
            'timestamp': datetime.now().isoformat(),
            'user': self.user,
            'badges': self.badges
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        print(f"💾 Demo data saved to {filename}")

    def run_demo(self):
        """Run full demo simulation."""
        print("🚀 Hacktoberfest 2025 Badge System Demo")
        print("=" * 50)

        self.show_progress()
        self.earn_badge('feature-creator')
        self.show_progress()
        self.show_statistics()
        self.save_demo_data()

        print("\n✨ Demo completed successfully!")
        print("🌐 Check web UI for badges and notifications.")

# Entry point
if __name__ == "__main__":
    demo = BadgeSystemDemo()
    demo.run_demo()
