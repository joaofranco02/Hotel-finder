"""
Script to create sample hotel dataset in XLSX format.
Run this script to generate the hoteis.xlsx file with sample data.
"""
import pandas as pd
from pathlib import Path

# Sample hotel data
hotels_data = [
    {
        "id": 1,
        "nome": "Hotel Plaza Lisboa",
        "endereco": "Rua das Flores, 123",
        "cidade": "Lisboa",
        "estado": "Lisboa",
        "pais": "Portugal",
        "preco_diaria": 150.00,
        "classificacao": 4.5,
        "descricao": "Hotel moderno no centro histórico de Lisboa"
    },
    {
        "id": 2,
        "nome": "Grand Hotel São Paulo",
        "endereco": "Av. Paulista, 1000",
        "cidade": "São Paulo",
        "estado": "SP",
        "pais": "Brasil",
        "preco_diaria": 200.00,
        "classificacao": 4.8,
        "descricao": "Hotel de luxo na Avenida Paulista"
    },
    {
        "id": 3,
        "nome": "Hotel Copacabana Beach",
        "endereco": "Av. Atlântica, 500",
        "cidade": "Rio de Janeiro",
        "estado": "RJ",
        "pais": "Brasil",
        "preco_diaria": 350.00,
        "classificacao": 5.0,
        "descricao": "Vista privilegiada para a praia de Copacabana"
    },
    {
        "id": 4,
        "nome": "Pousada Recanto Verde",
        "endereco": "Estrada do Parque, 45",
        "cidade": "Gramado",
        "estado": "RS",
        "pais": "Brasil",
        "preco_diaria": 180.00,
        "classificacao": 4.2,
        "descricao": "Pousada aconchegante na serra gaúcha"
    },
    {
        "id": 5,
        "nome": "Hotel Porto Alegre Centro",
        "endereco": "Rua dos Andradas, 234",
        "cidade": "Porto Alegre",
        "estado": "RS",
        "pais": "Brasil",
        "preco_diaria": 120.00,
        "classificacao": 3.8,
        "descricao": "Localização central e ótimo custo-benefício"
    },
    {
        "id": 6,
        "nome": "Resort Praia do Forte",
        "endereco": "Av. do Farol, s/n",
        "cidade": "Salvador",
        "estado": "BA",
        "pais": "Brasil",
        "preco_diaria": 450.00,
        "classificacao": 4.9,
        "descricao": "Resort all-inclusive à beira-mar"
    },
    {
        "id": 7,
        "nome": "Hotel Business Brasília",
        "endereco": "SHS Quadra 6, Bloco A",
        "cidade": "Brasília",
        "estado": "DF",
        "pais": "Brasil",
        "preco_diaria": 180.00,
        "classificacao": 4.0,
        "descricao": "Hotel executivo no setor hoteleiro"
    },
    {
        "id": 8,
        "nome": "Pousada Olinda Colonial",
        "endereco": "Rua do Amparo, 150",
        "cidade": "Olinda",
        "estado": "PE",
        "pais": "Brasil",
        "preco_diaria": 140.00,
        "classificacao": 4.3,
        "descricao": "Charme colonial no centro histórico"
    },
    {
        "id": 9,
        "nome": "Hotel Manaus Amazônia",
        "endereco": "Av. Eduardo Ribeiro, 789",
        "cidade": "Manaus",
        "estado": "AM",
        "pais": "Brasil",
        "preco_diaria": 160.00,
        "classificacao": 4.1,
        "descricao": "Portal de entrada para a Amazônia"
    },
    {
        "id": 10,
        "nome": "Hotel Belo Horizonte Central",
        "endereco": "Av. Afonso Pena, 1500",
        "cidade": "Belo Horizonte",
        "estado": "MG",
        "pais": "Brasil",
        "preco_diaria": 130.00,
        "classificacao": 3.9,
        "descricao": "Localização estratégica no centro da cidade"
    },
    {
        "id": 11,
        "nome": "Hotel Curitiba Garden",
        "endereco": "Rua XV de Novembro, 300",
        "cidade": "Curitiba",
        "estado": "PR",
        "pais": "Brasil",
        "preco_diaria": 145.00,
        "classificacao": 4.4,
        "descricao": "Conforto e elegância no coração de Curitiba"
    },
    {
        "id": 12,
        "nome": "Florianópolis Beach Hotel",
        "endereco": "Av. das Rendeiras, 2000",
        "cidade": "Florianópolis",
        "estado": "SC",
        "pais": "Brasil",
        "preco_diaria": 280.00,
        "classificacao": 4.6,
        "descricao": "Vista panorâmica para o mar na Ilha da Magia"
    },
    {
        "id": 13,
        "nome": "Hotel Recife Boa Viagem",
        "endereco": "Av. Boa Viagem, 5000",
        "cidade": "Recife",
        "estado": "PE",
        "pais": "Brasil",
        "preco_diaria": 170.00,
        "classificacao": 4.2,
        "descricao": "À beira-mar na praia de Boa Viagem"
    },
    {
        "id": 14,
        "nome": "Hotel Fortaleza Sol",
        "endereco": "Av. Beira Mar, 3500",
        "cidade": "Fortaleza",
        "estado": "CE",
        "pais": "Brasil",
        "preco_diaria": 190.00,
        "classificacao": 4.3,
        "descricao": "Frente para a praia de Iracema"
    },
    {
        "id": 15,
        "nome": "Porto Boutique Hotel",
        "endereco": "Rua das Flores, 75",
        "cidade": "Porto",
        "estado": "Porto",
        "pais": "Portugal",
        "preco_diaria": 165.00,
        "classificacao": 4.7,
        "descricao": "Boutique hotel no centro histórico do Porto"
    },
]


def create_dataset():
    """Create the XLSX dataset file."""
    # Create DataFrame
    df = pd.DataFrame(hotels_data)
    
    # Ensure directory exists
    dataset_dir = Path("dataset")
    dataset_dir.mkdir(exist_ok=True)
    
    # Save to XLSX
    output_file = dataset_dir / "hoteis.xlsx"
    df.to_excel(output_file, index=False, engine='openpyxl')
    
    print(f"✅ Dataset created successfully at: {output_file}")
    print(f"📊 Total hotels: {len(hotels_data)}")
    print(f"🏙️  Cities: {df['cidade'].nunique()}")
    print(f"💰 Price range: R$ {df['preco_diaria'].min():.2f} - R$ {df['preco_diaria'].max():.2f}")


if __name__ == "__main__":
    create_dataset()
