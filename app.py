"""
app.py - Web Interface for Endee RAG Chatbot

A simple Flask-based web interface for the RAG chatbot.
Run with: python app.py
Access at: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from sentence_transformers import SentenceTransformer
from endee import Client
import logging

# Initialize Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global variables for model and client
model = None
client = None
collection = None

# Configuration
CONFIG = {
    'MODEL_NAME': 'all-MiniLM-L6-v2',
    'COLLECTION_NAME': 'study_notes',
    'TOP_K': 3,
    'ENDEE_HOST': '127.0.0.1',
    'ENDEE_PORT': 8000,
    'DEBUG': True
}


def initialize():
    """Initialize model and Endee client"""
    global model, client, collection
    
    try:
        logger.info("Loading embedding model...")
        model = SentenceTransformer(CONFIG['MODEL_NAME'])
        
        logger.info("Connecting to Endee...")
        client = Client(
            host=CONFIG['ENDEE_HOST'],
            port=CONFIG['ENDEE_PORT']
        )
        
        collection = client.get_collection(CONFIG['COLLECTION_NAME'])
        logger.info("✅ Initialization complete!")
        return True
    except Exception as e:
        logger.error(f"Initialization failed: {e}")
        return False


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/search', methods=['POST'])
def search():
    """API endpoint for semantic search"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        
        if not query:
            return jsonify({'error': 'Empty query'}), 400
        
        # Encode query
        query_embedding = model.encode(query).tolist()
        
        # Search in Endee
        results = collection.search(
            vector=query_embedding,
            top_k=CONFIG['TOP_K']
        )
        
        # Format results
        formatted_results = []
        for i, result in enumerate(results, 1):
            text = result.get('metadata', {}).get('text', '')
            formatted_results.append({
                'rank': i,
                'text': text[:500] + '...' if len(text) > 500 else text,
                'full_text': text
            })
        
        return jsonify({
            'success': True,
            'query': query,
            'results': formatted_results,
            'count': len(formatted_results)
        })
    
    except Exception as e:
        logger.error(f"Search error: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def stats():
    """Get database statistics"""
    try:
        collections = client.list_collections()
        return jsonify({
            'collections': collections,
            'current_collection': CONFIG['COLLECTION_NAME'],
            'model': CONFIG['MODEL_NAME']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'rag-chatbot'}), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    logger.error(f"Server error: {error}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Initialize before starting server
    if initialize():
        logger.info(f"Starting app on http://localhost:5000")
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=CONFIG['DEBUG']
        )
    else:
        logger.error("Failed to initialize app")
        exit(1)
