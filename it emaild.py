#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KoboToolbox EU - Account Creator (IT Prefix Mode + Skip Mode + Dynamic Passwords)
"""

import time
import csv
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

# ============================================================
# CONFIGURATION
# ============================================================
BASE_EMAIL = "lifemakersclub.it" 
OUTPUT_DIR = Path.home() / "kobo_accounts"
OUTPUT_CSV = OUTPUT_DIR / "kobo_accounts_log.csv"

# الجامعات المسجلة سابقاً لتخطيها مع الحفاظ على الترتيب الأصلي للباسوورد
COMPLETED_UNIVERSITIES = [
    
    
]

# ============================================================
# UNIVERSITIES LIST - ALL LOWERCASE WITH "it_" PREFIX
# ============================================================
UNIVERSITIES = [
    "it_cairo_unielm",       
    "it_benha_unielm",        
    "it_mti_unielm",         
    "it_azhar_unielm",
    "it_benisuef_unielm",
    "it_minia_unielm",
    "it_southvalley_unielm",
    "it_sohag_unielm",
    "it_aswan_unielm",
    "it_suezcanal_unielm",
    "it_suez_unielm",
    "it_ramadan_unielm",
    "it_tanta_unielm",
    "it_matrouh_unielm",
    "it_mansoura_unielm",
    "it_menoufia_unielm",
    "it_sadat_unielm",
    "it_reyada_unielm",
    "it_alex_unielm",
    "it_assiut_unielm",
    "it_eelu_unielm",
    "it_sphinx_unielm",
    "it_luxor_unielm",
    "it_tafahna_unielm",
    "it_matrouh2_unielm",
    "it_newvalley_unielm",
    "it_luxorpublic_unielm",
    "it_luxornational_unielm",
    "it_sinai_unielm",
    "it_arish_unielm",
    "it_est_unielm",
    "it_theba_unielm",
    "it_newcairo_unielm",
    "it_lotus_unielm",
    "it_hightech_unielm",
    "it_socialwork_unielm",
    "it_ahram_unielm",
    "it_engluxor_unielm",
    "it_menoufianat_unielm",
    "it_mansouranat_unielm",
    "it_zagazig_unielm",
    "it_merit_unielm",
    "it_ainshams_unielm",
    "it_qena_unielm",
    "it_qena2_unielm",
    "it_azharassiut_unielm",
]

# ============================================================
# HELPER FUNCTIONS
# ============================================================

def ensure_output_dir():
    """إنشاء مجلد الإخراج إذا لم يكن موجوداً"""
    OUTPUT_DIR.mkdir(exist_ok=True)
    if not OUTPUT_CSV.exists():
        with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["#", "timestamp", "username", "email", "password", "status"])

def log_account(index, username, email, password, status):
    """تسجيل الحساب في ملف CSV"""
    with open(OUTPUT_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([index, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), username, email, password, status])

def setup_driver():
    """إعداد متصفح Chrome"""
    print("🚀 Launching Chrome...")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    return driver

# ============================================================
# MAIN FUNCTION
# ============================================================

def main():
    print("="*70)
    print("    KoboToolbox EU - Fully Automated Account Creator (IT Mode)")
    print("="*70)
    
    print(f"✅ Total universities in list: {len(UNIVERSITIES)}")
    print(f"⏭️ Scheduled to skip: {', '.join(COMPLETED_UNIVERSITIES)}")
    print("🚀 Starting instantly...")
    print("="*70)
    
    ensure_output_dir()
    driver = setup_driver()
    successful = 0
    
    try:
        for i, username in enumerate(UNIVERSITIES, 1):
            # دالة تخطي الجامعات التي انتهت بالفعل
            if username in COMPLETED_UNIVERSITIES:
                print(f"⏭️ Skipping {username} (Index {i}) - Already completed.")
                continue
                
            print(f"\n{'='*70}")
            print(f"📝 Processing Account {i}/{len(UNIVERSITIES)}: {username}")
            print(f"{'='*70}")
            
            # تحضير البيانات بديناميكية ترتيب الباسوورد الجديد (i يمثل الترتيب الأصلي)
            password = f"{username}_{i}"
            email = f"{BASE_EMAIL}+{username}@gmail.com"
            full_name = username.replace("_", " ").title()
            
            try:
                # 1. فتح صفحة التسجيل
                driver.get("https://eu.kobotoolbox.org/accounts/signup/")
                
                # الانتظار حتى تحميل الصفحة وظهور حقل اليوزر
                wait = WebDriverWait(driver, 15)
                username_field = wait.until(EC.presence_of_element_located((By.NAME, "username")))
                
                # 2. ملء حقل الاسم الكامل
                full_name_filled = False
                for locator in [(By.ID, "id_name"), (By.NAME, "name"), (By.NAME, "full_name"), (By.XPATH, "//input[@name='name' or @name='full_name']")]:
                    try:
                        fullname_field = driver.find_element(*locator)
                        fullname_field.clear()
                        fullname_field.send_keys(full_name)
                        full_name_filled = True
                        print("✅ Filled: Full Name")
                        break
                    except:
                        continue
                if not full_name_filled:
                    print("⚠️ Could not fill Full Name field automatically")
                
                # 3. ملء البيانات النصية الأساسية الأخرى
                username_field.clear()
                username_field.send_keys(username)
                
                email_field = driver.find_element(By.NAME, "email")
                email_field.clear()
                email_field.send_keys(email)
                
                password_field = driver.find_element(By.NAME, "password1")
                password_field.clear()
                password_field.send_keys(password)
                
                password2_field = driver.find_element(By.NAME, "password2")
                password2_field.clear()
                password2_field.send_keys(password)
                print("✅ Filled: Username, Email, Password")

                # 4. اختيار الدولة (Country -> Egypt) تلقائياً
                try:
                    country_elem = driver.find_element(By.NAME, "country")
                    country_select = Select(country_elem)
                    try:
                        country_select.select_by_visible_text("Egypt")
                    except:
                        country_select.select_by_value("EGY")
                    print("✅ Selected: Country (Egypt)")
                except:
                    print("⚠️ Could not select Country automatically")

                # 5. اختيار القطاع (Sector -> Information/Media) تلقائياً
                try:
                    sector_elem = driver.find_element(By.NAME, "sector")
                    sector_select = Select(sector_elem)
                    try:
                        sector_select.select_by_visible_text("Information/Media")
                    except:
                        for option in sector_select.options:
                            if "Information" in option.text:
                                option.click()
                                break
                    print("✅ Selected: Sector (Information/Media)")
                except:
                    print("⚠️ Could not select Sector automatically")

                # 6. اختيار نوع المؤسسة (Org Type -> Non-profit organization) تلقائياً
                try:
                    try:
                        org_type_elem = driver.find_element(By.NAME, "org_type")
                    except:
                        org_type_elem = driver.find_element(By.NAME, "organization_type")
                        
                    org_type_select = Select(org_type_elem)
                    try:
                        org_type_select.select_by_visible_text("Non-profit organization")
                    except:
                        for option in org_type_select.options:
                            if "Non-profit" in option.text or "NGO" in option.text:
                                option.click()
                                break
                    print("✅ Selected: Organization Type (Non-profit)")
                except:
                    print("⚠️ Could not select Organization Type automatically")
                
                # 7. ملء اسم المؤسسة (Organization Name) بنظام هجين صارم (سيلينيوم + جاوا سكربت)
                org_filled = False
                org_locators = [
                    (By.ID, "id_organization"),
                    (By.NAME, "organization"),
                    (By.XPATH, "//input[@name='organization']"),
                    (By.XPATH, "//label[contains(normalize-space(.), 'Organization name')]/..//input"),
                    (By.XPATH, "//label[contains(normalize-space(.), 'Organization name')]/following-sibling::input")
                ]
                
                for locator in org_locators:
                    try:
                        org_field = driver.find_element(*locator)
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", org_field)
                        time.sleep(0.3)
                        org_field.click()
                        org_field.clear()
                        org_field.send_keys("LifeMakers")
                        
                        driver.execute_script("arguments[0].value = 'LifeMakers';", org_field)
                        org_filled = True
                        print("✅ Filled: Organization Name (LifeMakers)")
                        break
                    except:
                        continue
                        
                if not org_filled:
                    try:
                        org_field = driver.find_element(By.XPATH, "//select[contains(@name, 'type') or contains(@name, 'country')]/../../..//input[not(@value)]")
                        driver.execute_script("arguments[0].value = 'LifeMakers';", org_field)
                        print("✅ Filled: Organization Name (Via backup script)")
                    except:
                        print("⚠️ Could not fill Organization Name field automatically")
                
                # 8. التوقف لتدخل العنصر البشري (الشروط والكابتشا والـ Submit)
                print(f"\n{'='*60}")
                print(f"👤 Username: {username}")
                print(f"📛 Full Name: {full_name}")
                print(f"📧 Email:    {email}")
                print(f"🔑 Password: {password}  <-- (Dynamic Suffix _{i})")
                print(f"{'-'*70}")
                print("✋ البيانات جاهزة تماماً ومملوءة بالكامل!")
                print("   1. علم على موافقة الشروط (Terms)")
                print("   2. حل كود الـ reCAPTCHA")
                print("   3. اضغط على زر Create Account في الموقع")
                print(f"{'='*60}")
                
                # الانتظار هنا لضغطة الـ ENTER بعد إتمام العملية في الموقع لشاشتك المفضلة
                input("\n⭐ بعد ما تضغط Submit في المتصفح وتخلص الحساب، ارجع هنا واضغط ENTER عشان ننقل ع الـ بعده... ⭐\n")
                
                # 9. التحقق من نجاح العملية وحفظها
                time.sleep(2)
                current_url = driver.current_url
                
                if "confirm-email" in current_url or "dashboard" in current_url:
                    print(f"🎉 SUCCESS! Account created: {username}")
                    log_account(i, username, email, password, "SUCCESS")
                    successful += 1
                else:
                    user_input = input("Was the account created successfully? (y/n): ").lower()
                    if user_input == 'y':
                        log_account(i, username, email, password, "SUCCESS")
                        successful += 1
                    else:
                        log_account(i, username, email, password, "FAILED")
                
                # 10. أخذ ريست 3 ثواني قبل الدخول في الدورة الجديدة تلقائياً
                print("⏳ Resting for 3 seconds before opening the next university form...")
                time.sleep(3)
                
            except Exception as e:
                print(f"❌ ERROR inside loop: {str(e)}")
                log_account(i, username, email, password, f"ERROR: {str(e)}")
                input("Press ENTER to continue to next account...")
    
    finally:
        driver.quit()
        print("\n" + "="*70)
        print("🎉 ALL DONE!")
        print("="*70)
        print(f"✅ Total successful accounts this run: {successful}")
        print(f"📁 Log saved to: {OUTPUT_CSV}")
        print("="*70)

if __name__ == "__main__":
    main()
