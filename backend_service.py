"""
Helixar Backend API Service
============================
REST API to expose dashboard data to the frontend.
Uses Flask to serve data from the data_adapter.
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import data_adapter
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes to allow frontend access


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'service': 'Helixar Backend API'
    })


@app.route('/api/dashboard/<twitter_user>', methods=['GET'])
@app.route('/api/dashboard', methods=['GET'])
def get_dashboard(twitter_user=None):
    """
    Get complete dashboard data for a user.
    
    Query Parameters:
        twitter_user (str): Twitter username (default: 'vedantbuilds')
        linkedin_user (str): LinkedIn username (default: 'vedantswami')
    
    Returns:
        JSON: Dashboard data including user, pulse_data, recent_feed, and metrics
    """
    # Get parameters
    if not twitter_user:
        twitter_user = request.args.get('twitter_user', 'vedantbuilds')
    linkedin_user = request.args.get('linkedin_user', 'vedantswami')
    
    try:
        # Get data from adapter
        data = data_adapter.get_dashboard_data(
            twitter_user=twitter_user,
            linkedin_user=linkedin_user
        )
        
        # Convert DataFrame to dict for JSON serialization
        pulse_data_dict = data['pulse_data'].to_dict('records') if not data['pulse_data'].empty else []
        
        response = {
            'success': True,
            'data': {
                'user': data['user'],
                'pulse_data': pulse_data_dict,
                'recent_feed': data['recent_feed'],
                'metrics': data['metrics']
            }
        }
        
        return jsonify(response)
        
    except FileNotFoundError as e:
        return jsonify({
            'success': False,
            'error': f'Data not found for user {twitter_user}. Please fetch data first.',
            'details': str(e)
        }), 404
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': 'Internal server error',
            'details': str(e)
        }), 500


@app.route('/api/pulse/<twitter_user>', methods=['GET'])
@app.route('/api/pulse', methods=['GET'])
def get_pulse(twitter_user=None):
    """
    Get pulse (time-series) data only.
    
    Query Parameters:
        twitter_user (str): Twitter username (default: 'vedantbuilds')
        linkedin_user (str): LinkedIn username (default: 'vedantswami')
    
    Returns:
        JSON: Pulse data array
    """
    if not twitter_user:
        twitter_user = request.args.get('twitter_user', 'vedantbuilds')
    linkedin_user = request.args.get('linkedin_user', 'vedantswami')
    
    try:
        data = data_adapter.get_dashboard_data(
            twitter_user=twitter_user,
            linkedin_user=linkedin_user
        )
        
        pulse_data_dict = data['pulse_data'].to_dict('records') if not data['pulse_data'].empty else []
        
        return jsonify({
            'success': True,
            'data': pulse_data_dict
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/feed/<twitter_user>', methods=['GET'])
@app.route('/api/feed', methods=['GET'])
def get_feed(twitter_user=None):
    """
    Get recent feed (posts) data only.
    
    Query Parameters:
        twitter_user (str): Twitter username (default: 'vedantbuilds')
        linkedin_user (str): LinkedIn username (default: 'vedantswami')
    
    Returns:
        JSON: Recent feed array
    """
    if not twitter_user:
        twitter_user = request.args.get('twitter_user', 'vedantbuilds')
    linkedin_user = request.args.get('linkedin_user', 'vedantswami')
    
    try:
        data = data_adapter.get_dashboard_data(
            twitter_user=twitter_user,
            linkedin_user=linkedin_user
        )
        
        return jsonify({
            'success': True,
            'data': data['recent_feed']
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("\n" + "="*70)
    print("Helixar Backend API Server")
    print("="*70)
    print("\nEndpoints:")
    print("  GET  /api/health")
    print("  GET  /api/dashboard/<twitter_user>")
    print("  GET  /api/pulse/<twitter_user>")
    print("  GET  /api/feed/<twitter_user>")
    print("\nQuery Parameters (optional):")
    print("  twitter_user  - Twitter username (default: vedantbuilds)")
    print("  linkedin_user - LinkedIn username (default: vedantswami)")
    print("\nExample:")
    print("  http://localhost:5000/api/dashboard/vedantbuilds")
    print("="*70 + "\n")
    
    # Run on port 5000
    app.run(debug=True, port=5000, host='0.0.0.0')
