Family MF Wealth - iPhone / iPad / Android ऐप   (v2.3.9)
Developed by Satish Soni, S Kumar & Associates
=====================================================================

यह ऐप सिर्फ़ value देखने के लिए है। CAS import, entry और बदलाव PC पर ही करें।
NAV ऐप खुद लाता है, PC बंद हो तब भी।


भाग 1 - ऐप को GitHub पर रखना (सिर्फ़ एक बार)
---------------------------------------------
1. github.com पर sign in करें। ऊपर + दबाकर "New repository" चुनें।
   नाम: family-mf-value     Public चुनें     Create repository।
   (मुफ़्त GitHub Pages के लिए Public ज़रूरी है। इसमें आपका कोई data नहीं जाता,
   सिर्फ़ ऐप का code और सबकी सार्वजनिक NAV रहती है।)
2. Settings > Pages > Build and deployment > Source में "GitHub Actions" चुनें।
3. Code tab > "uploading an existing file" दबाएँ। इस फ़ोल्डर (iPhone-iPad-App) के
   अंदर की सारी चीज़ें (.github फ़ोल्डर समेत) खींचकर छोड़ें > Commit changes।
4. Actions tab खोलें। "Publish app and daily NAV" पर हरा निशान आने दें।
   * सूची में यह न दिखे तो .github फ़ोल्डर upload नहीं हुआ:
     Code > Add file > Create new file, नाम में यह लिखें
         .github/workflows/publish.yml
     और इस फ़ोल्डर की .github\workflows\publish.yml का पूरा text paste करके Commit करें।
   * लाल निशान आए तो step 2 जाँचें, फिर Actions में "Re-run all jobs" दबाएँ।
5. ऐप का पता:  https://आपका-github-नाम.github.io/family-mf-value/


भाग 2 - PC (एक बार)
--------------------
1. Software में बाईं तरफ "iPhone / iPad App" खोलें।
2. OneDrive का फ़ोल्डर देखें, app password डालें (कम से कम 8 अक्षर)।
3. "Save and create file" दबाएँ। FamilyMFWealth-Mobile.json बन जाएगी।
4. नीचे "Match: this software and the app" में सब Matched होना चाहिए।


भाग 3 - iPhone / iPad (हर device में एक बार)
---------------------------------------------
1. Safari में ऐप का पता खोलें > Share > Add to Home Screen।
2. अब ऐप को icon से खोलें (Safari से नहीं)।
3. "Choose file from OneDrive" > Browse > OneDrive > FamilyMFWealth-Mobile.json।
   OneDrive न दिखे तो App Store से OneDrive ऐप लगाकर sign in करें, फिर Files ऐप में
   Browse > ... > Edit से OneDrive चालू करें।
4. App password डालें और 6 अंकों का PIN बनाएँ।

Android में Chrome से वही पता खोलें > मेनू > Add to Home screen।


रोज़ का इस्तेमाल
----------------
* ऐप खोलें, PIN डालें। NAV अपने आप नई होती है (AMFI रात को देता है)।
* PC पर नई खरीद, SIP, redemption या CAS import के बाद ही ऐप में
  Update > "Choose file from OneDrive" से फ़ाइल दोबारा चुनें। Password नहीं माँगेगा।


ज़रूरी सावधानी
--------------
* FamilyMFWealth-Mobile.json को GitHub पर कभी upload न करें। वह सिर्फ़ OneDrive में रहे।
* App password भूल जाएँ तो PC पर नया बना लें। PIN भूल जाएँ तो ऐप में "Forgot PIN"।
* Shares का भाव CAS वाला रहता है। XIRR एक साल की history के बाद दिखता है।


v2.3.7 में नया
---------------------------------------------
* सदस्य के नाम पर दबाने से उसके सारे investment सीधे दिखते हैं।
* Insights tab: benchmark से तुलना, risk, tax और harvesting, SIP की अगली तारीख़ें, goals,
  planner, दो funds की तुलना और 3 साल के transactions।
* Ratios: Sharpe, Sortino, Alpha, Beta समेत सारे technical ratios, 1, 3 और 5 साल के लिए।
* Face ID / fingerprint: Update > Security > "Turn on Face ID / fingerprint"।
  iPhone पर iOS 18 या नया चाहिए। PIN भी चलता रहेगा।
* आँख वाला बटन रकम छिपाता है। Share बटन summary भेजता है।
* PC software > iPhone / iPad App > "Publish app" से ऐप सीधे GitHub पर जाता है।
  इसके लिए एक बार GitHub token बनाकर वहीं डालें। तरीक़ा उसी page पर लिखा है।
* नया logo Home Screen पर तभी दिखेगा जब पुराना icon हटाकर फिर से "Add to Home Screen" करेंगे।
  इसके बाद फ़ाइल, app password और PIN फिर से देना होगा।

v2.3.9: manual entry अपने-आप app में
---------------------------------------------
* PC software > iPhone / iPad App > "Turn on automatic update" एक बार दबाएँ (GitHub token पहले डालें)।
* इसके बाद app में OneDrive की फ़ाइल एक बार फिर चुनें। आगे से फ़ाइल चुनने की ज़रूरत नहीं।
* Data की एक encrypted copy आपके public GitHub repository में जाती है। उसकी चाबी सिर्फ़ PC और
  OneDrive की फ़ाइल में रहती है। बंद करने पर copy GitHub से हट जाती है।
