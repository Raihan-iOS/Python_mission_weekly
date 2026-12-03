
# 🎯 পাইথন মিশন ১ (সোমবার): বিদ্যুৎ বিল ক্যালকুলেটর ⚡
# মাস শেষে বিদ্যুৎ বিল এলে অনেকেই ভাবেন, "৩৫০ ইউনিট × ১০ টাকা = ৩৫০০ টাকা, কিন্তু বিল কম এলো কেন?" কারণ বিল হিসাব হয় ধাপে ধাপে (slab)। প্রথম কয়েক ইউনিট সস্তা, তারপর দাম বাড়তে থাকে। আজ আপনি এমন একটা প্রোগ্রাম বানাবেন যেটা ঠিক এভাবে হিসাব করবে।

# 📋 এই মিশনের রেট (অনুশীলনের জন্য ধরে নেওয়া)
# ১ থেকে ৭৫ ইউনিট: ৳৫ প্রতি ইউনিট
# ৭৬ থেকে ২০০ ইউনিট: ৳৭ প্রতি ইউনিট
# ২০১ থেকে ৩০০ ইউনিট: ৳৮ প্রতি ইউনিট
# ৩০০ ইউনিটের বেশি: ৳১০ প্রতি ইউনিট
# ডিমান্ড চার্জ: প্রতি মাসে ৳৫০ (ফিক্সড)
# VAT: (বিদ্যুৎ খরচ + ডিমান্ড চার্জ)-এর উপর ৫%
# ⚠️ খেয়াল করুন: ১৫০ ইউনিট হলে পুরো ১৫০ ইউনিটে ৳৭ ধরা যাবে না। প্রথম ৭৫ ইউনিট ৳৫ করে, বাকি ৭৫ ইউনিট ৳৭ করে।

# 📝 যা করবেন
# ইউজারের কাছ থেকে গ্রাহকের নাম আর মোট ইউনিট input নিন
# if/elif দিয়ে ধাপে ধাপে বিদ্যুৎ খরচ বের করুন
# ডিমান্ড চার্জ আর VAT যোগ করুন
# f-string দিয়ে সুন্দর একটা বিলের রসিদ প্রিন্ট করুন। টাকা দশমিকের পর ২ ঘর পর্যন্ত দেখাবে (যেমন ৳997.50)
# ইউনিট মাইনাস দিলে বিল না বানিয়ে লিখবে: "ইউনিট মাইনাস হতে পারে না"
# 🧪 এই টেস্টগুলো দিয়ে মিলিয়ে নিন
# ০ ইউনিট → মোট ৳52.50
# ৫০ ইউনিট → মোট ৳315.00
# ১৫০ ইউনিট → মোট ৳997.50
# ৩৫০ ইউনিট → মোট ৳2730.00
# -২০ ইউনিট → এরর মেসেজ
# চারটা উত্তর মিললে বুঝবেন আপনার লজিক ঠিক আছে ✅

total_units = float(input("Enter your total Unit:"))

if total_units < 0:
    print("Unit cannot be negative!! \n")
else:
    print(f"\nYour Total Units:             {total_units}\n")
    electricity_cost = 0.0

    if  total_units <=  75:
        electricity_cost = electricity_cost + (total_units * 5)
        print(f"1 - 75 Units cost:            {electricity_cost} TAKA \n")
        print(f"------------------------------------------")
        print(f"Total Units cost:             {electricity_cost} TAKA \n")

    elif total_units <= 200:
        electricity_cost = electricity_cost + (75 * 5)
        print(f"1 - 75 Units cost:            {75 * 5} TAKA \n")
        total_units = total_units - 75
        electricity_cost = electricity_cost + (total_units * 7)
        print(f"76 - 200 Units cost:          {total_units * 7} TAKA \n")
        print(f"------------------------------------------")
        print(f"Total Units cost:             {electricity_cost} TAKA \n")
    elif total_units <= 300:
        electricity_cost = electricity_cost + (75 * 5)
        print(f"1 - 75 Units cost:            {75 * 5} TAKA \n")
        total_units = total_units - 75
        electricity_cost = electricity_cost + (125 * 7)
        print(f"76 - 200 Units cost:          {125 * 7} TAKA \n")
        total_units = total_units - 125
        electricity_cost = electricity_cost + (total_units * 8)
        print(f"201 - 300 Units cost:         {total_units * 8} TAKA \n")
        print(f"------------------------------------------")
        print(f"Total Units cost:             {electricity_cost} TAKA \n")

    elif total_units > 300:
        electricity_cost = electricity_cost + (75 * 5)
        print(f"1 - 75 Units cost:            {75 * 5} TAKA \n")
        total_units = total_units - 75
        electricity_cost = electricity_cost + (125 * 7)
        print(f"76 - 200 Units cost:          {125 * 7} TAKA \n")
        total_units = total_units - 125
        electricity_cost = electricity_cost + (100 * 8)
        print(f"201 - 300 Units cost:         {100 * 8} TAKA \n")
        total_units = total_units - 100
        electricity_cost = electricity_cost + (total_units * 10)
        print(f"More than 300 Units cost:     {total_units * 10} TAKA \n")
        print(f"------------------------------------------")
        print(f"Total Units cost:             {electricity_cost} TAKA \n")

    else:
        print("Unit cannot be negative")




    vat = ((electricity_cost + 50) * 5)/100
    total_payable_electricity_cost = electricity_cost + 50 + vat 
    print(f"\nTotal Units Cost:          {electricity_cost:.2f} TAKA +")
    print(f"Demand Charge:             50.00 TAKA +")
    print(f"VAT:                       {vat:.2f} TAKA")
    print(f"------------------------------------------")
    print(f"TOTAL ELECTRICITY BILL:    {total_payable_electricity_cost:.2f} TAKA \n")








