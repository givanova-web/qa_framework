# QA Automation Framework 

Automated UI tests using **Python + Selenium + PyTest + Page Object Model**

A small but working automation framework designed to demonstrate clean structure, maintainability, and real-world test cases.  

##  What’s included

- Page Object Model (POM) structure  
  - BasePage with reusable methods (open, click, type, visibility checks)  
  - LoginPage with login logic  
- Tests:
  - `test_login.py` — valid login test  
  - `test_login_negative.py` — invalid username, invalid password, empty-fields negative tests  
- Project structure ready for expansion (cart pages, search pages, etc.)  
- `requirements.txt` — easy to install dependencies  
- GitHub Actions CI (optional) — tests can run automatically on push/PR  
- Clean code and good practices: reusable locators, fixtures, helpers  

##  How to run

1. Clone the repo  
   ```bash
   git clone https://github.com/givanova-web/qa_framework.git
   cd qa_framework
   ```  
2. (Optional) Create a virtual environment:  
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # on Mac/Linux  
   ```  
3. Install dependencies:  
   ```bash
   python3 -m pip install -r requirements.txt
   ```  
4. Run tests:  
   ```bash
   pytest -v
   ```  
5. View results in console (or configure a reporter if you expand)  

##  How it's structured

```
qa_framework/
│
├── config/             # environment & configuration data  
│   └── config.py
├── pages/              # Page Object Models  
│   ├── base_page.py  
│   └── login_page.py  
├── utils/              # helpers and factories  
│   └── driver_factory.py  
├── tests/              # pytest test files  
│   ├── test_login.py  
│   └── test_login_negative.py  
├── requirements.txt    # python dependencies  
├── .gitignore  
└── README.md           # this file  
```

##  Why this matters

- Shows you know good architecture (POM, modular code)  
- Easily scalable — you can add more pages/tests without messy structure  
- Demonstrates real-world skills: Selenium, PyTest, Git, GitHub repo + workflow  

##  What to add next

- More test scenarios (cart flow, search, user profile)  
- API tests / backend tests  
- Reporting (Allure, HTML reports)  
- CI/CD integration (GitHub Actions, Jenkins)  
- Parameterization and data-driven tests  
- Docker / headless browser support for CI  

##  Contact / Use

Use this project as a portfolio demonstration when you apply for QA Automation positions.  
Feel free to clone, modify, and build on it as you grow.  

