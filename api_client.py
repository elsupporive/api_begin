"""
Simple API Client for Authorization API
"""
import requests


class AuthAPI:
    """Client for Authorization API"""
    
    def __init__(self, base_url="http://ask.portnov.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
    
    def sign_up(self, email, name, password):
        """
        POST /sign-up - Create new user
        
        Returns:
            Response object
        """
        data = {
            "email": email,
            "name": name,
            "password": password
        }
        response = self.session.post(f"{self.base_url}/sign-up", json=data)
        return response
    
    def sign_in(self, email, password):
        """
        POST /sign-in - Sign in user
        
        Returns:
            Response object
        """
        data = {
            "email": email,
            "password": password
        }
        response = self.session.post(f"{self.base_url}/sign-in", json=data)
        return response
    
    def activate(self, user_id, activation_code):
        """
        GET /activate/:userId/:activationCode - Activate user
        
        Returns:
            Response object
        """
        response = self.session.get(f"{self.base_url}/activate/{user_id}/{activation_code}")
        return response