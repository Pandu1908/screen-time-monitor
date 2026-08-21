print("📱 SCREEN TIME MONITOR")

hours = float(input("Enter your daily mobile usage (hours): "))

if hours <= 2:
    print("✅ Excellent! Your screen time is under control.")
elif hours <= 4:
    print("⚠️ Moderate screen time. Try taking more breaks.")
else:
    print("🚨 High screen time! Consider reducing mobile usage.")

print("Remember to take regular breaks! 😊")
