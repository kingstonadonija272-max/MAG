# -*- coding: utf-8 -*-
"""
Projet : Système de Facturation Automatique avec Export TXT
Auteur : Collaborateur IA
Date : Juin 2026
TVA : 18% (Standard Côte d'Ivoire / Zone UEMOA)
"""

import datetime
import os

def generer_facture():
    print("=" * 50)
    print("       SYSTÈME DE FACTURATION AUTOMATIQUE       ")
    print("=" * 50)
    
    # 1. Collecte des informations client
    nom_client = input("Nom complet du client : ").strip()
    while not nom_client:
        nom_client = input("Le nom ne peut pas être vide. Nom du client : ").strip()
    
    articles = []
    
    # 2. Boucle d'ajout des articles
    print("\n--- Saisie des articles (tapez 'fin' pour terminer) ---")
    while True:
        nom_article = input("\nNom de l'article : ").strip()
        if nom_article.lower() == 'fin':
            break
        if not nom_article:
            print("Le nom de l'article ne peut pas être vide.")
            continue
            
        # Validation du prix unitaire
        try:
            prix_unitaire = float(input(f"Prix unitaire HT pour '{nom_article}' (en XOF) : "))
            if prix_unitaire < 0:
                print("Le prix ne peut pas être négatif.")
                continue
        except ValueError:
            print("Erreur : Veuillez entrer un nombre valide pour le prix.")
            continue
            
        # Validation de la quantité
        try:
            quantite = int(input(f"Quantité pour '{nom_article}' : "))
            if quantite <= 0:
                print("La quantité doit être supérieure à 0.")
                continue
        except ValueError:
            print("Erreur : Veuillez entrer un nombre entier pour la quantité.")
            continue
        
        # Calcul du total pour cet article et enregistrement
        total_article_ht = prix_unitaire * quantite
        articles.append({
            'nom': nom_article,
            'prix_ht': prix_unitaire,
            'qte': quantite,
            'total_ht': total_article_ht
        })
        print(f"-> '{nom_article}' ajouté avec succès.")

    # Vérification si la liste n'est pas vide
    if not articles:
        print("\n Aucun article n'a été saisi. Arrêt du programme.")
        return

    # 3. Calculs financiers (TVA à 18%)
    total_ht = sum(item['total_ht'] for item in articles)
    taux_tva = 0.18
    montant_tva = total_ht * taux_tva
    total_ttc = total_ht + montant_tva
    
    date_actuelle = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    # 4. Affichage du récapitulatif dans le terminal VS Code
    print("\n" + "=" * 45)
    print("             RÉCAPITULATIF FACTURE            ")
    print("=" * 45)
    print(f"Client : {nom_client}")
    print(f"Date   : {date_actuelle}")
    print("-" * 45)
    print(f"{'Article':<20} | {'Qté':<4} | {'Total HT (XOF)':<15}")
    print("-" * 45)
    for item in articles:
        print(f"{item['nom']:<20} | {item['qte']:<4} | {item['total_ht']:<15,.0f}")
    print("-" * 45)
    print(f"TOTAL HT   : {total_ht:,.0f} XOF")
    print(f"TVA (18%)  : {montant_tva:,.0f} XOF")
    print(f"TOTAL TTC  : {total_ttc:,.0f} XOF")
    print("=" * 45)

    # 5. Exportation des données dans un fichier .txt brut
    # Nettoyage du nom du client pour éviter les caractères interdits dans le nom de fichier
    nom_fichier_propre = "".join(x for x in nom_client if x.isalnum() or x in "._- ").strip()
    filename = f"facture_{nom_fichier_propre.replace(' ', '_')}.txt"
    
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("===================================================\n")
            f.write("                FACTURE OFFICIELLE                 \n")
            f.write("===================================================\n")
            f.write(f"Date/Heure : {date_actuelle}\n")
            f.write(f"Client     : {nom_client}\n")
            f.write("---------------------------------------------------\n")
            f.write(f"{'Désignation Article':<22} | {'Qté':<4} | {'Total HT (XOF)':<16}\n")
            f.write("---------------------------------------------------\n")
            for item in articles:
                f.write(f"{item['nom']:<22} | {item['qte']:<4} | {item['total_ht']:<16,.0f}\n")
            f.write("---------------------------------------------------\n")
            f.write(f"Total Global HT : {total_ht:,.0f} XOF\n")
            f.write(f"TVA (18%)       : {montant_tva:,.0f} XOF\n")
            f.write(f"TOTAL TTC       : {total_ttc:,.0f} XOF\n")
            f.write("===================================================\n")
            f.write("Merci pour votre confiance !\n")
            f.write("Modèle réutilisable pour intégration Word.\n")
        
        print(f"\n[Succès] Les données ont été exportées dans : '{os.path.abspath(filename)}'")
    except IOError:
        print("\n[Erreur] Impossible d'écrire le fichier d'export.")

if __name__ == '__main__':
    generer_facture()