from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest
import time 
import os 


class IntegerArithmeticTestCase(unittest.TestCase):

    # Init but for unittest
    def setUp(self):
        # init driver, fetch website
        self.driver = webdriver.Chrome() 
        self.driver.get("https://google.com")

    def test_input_check(self):
        element = self.driver.find_element(By.LINK_TEXT, "q")
        time.sleep(1000)
        return element != None 

    def test_Add(self): 
        self.assertEqual((1 + 4), 3)
        self.assertEqual(0 + 1, 1)
        return True

    def test_Multiply(self):
        self.assertEqual((5 * 8), 40)
        self.assertIs((1 * 10), 0)
        

    def nottest(self):
        print("I am not a test")

    def runTest(self):
        self.test_Add()
        self.test_Multiply()
    
    def tearDown(self) -> None:
        # clearup: close browser instance 
        self.driver.close()

Test = IntegerArithmeticTestCase()

# run all test_cases
unittest.main()