#A starter file for the HomeMatch application if you want to build your solution in a Python program instead of a notebook. 

import os
import csv
import chromadb


def index_real_estate():
    try:
        client = chromadb.PersistentClient(path="db")
        
        try:
            client.delete_collection(name="real_estate_listings")
        except:
            pass
        
        collection = client.create_collection(name="real_estate_listings")
        
        with open('real_estate_listings.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            listings = list(reader)
        
        if not listings:
            print("Error: No listings found in CSV file")
            return
        
        documents = []
        metadatas = []
        ids = []
        
        for i, listing in enumerate(listings):
            doc = f"{listing['Neighborhood']} - {listing['Price']} - {listing['Bedrooms']} bed, {listing['Bathrooms']} bath, {listing['House Size']}. {listing['Description']} {listing['Neighborhood Description']}"
            documents.append(doc)
            metadatas.append({
                "neighborhood": listing['Neighborhood'],
                "price": listing['Price'],
                "bedrooms": listing['Bedrooms'],
                "bathrooms": listing['Bathrooms'],
                "size": listing['House Size']
            })
            ids.append(f"listing_{i}")
        
        collection.add(documents=documents, metadatas=metadatas, ids=ids)
        
        print(f"Added {len(documents)} listings to ChromaDB")
        print(f"Database stored in: db/")
        
    except FileNotFoundError:
        print("Error: real_estate_listings.csv not found")
    except Exception as e:
        print(f"Error: {str(e)}")

def search_real_estate(user_preferences, n_results=5):
    try:
        client = chromadb.PersistentClient(path="db")
        collection = client.get_collection(name="real_estate_listings")
        
        results = collection.query(
            query_texts=[user_preferences],
            n_results=n_results
        )
        
        listings = []
        for i in range(len(results['ids'][0])):
            meta = results['metadatas'][0][i]
            doc = results['documents'][0][i]
            
            description = f"{meta['neighborhood']} - {meta['price']}\n"
            description += f"{meta['bedrooms']} bed, {meta['bathrooms']} bath, {meta['size']}\n"
            description += f"{doc.split('. ', 1)[1] if '. ' in doc else doc}"
            
            listings.append(description)
        
        return listings
        
    except Exception as e:
        print(f"Error searching listings: {str(e)}")
        return []
