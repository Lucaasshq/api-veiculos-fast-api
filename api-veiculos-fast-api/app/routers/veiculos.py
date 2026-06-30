from fastapi import APIRouter, HTTPException, status
from app.models import Veiculo, VeiculoCreate, VeiculoUpdate

router = APIRouter(prefix="/veiculos", tags=["Veículos"])

veiculo_db: list[dict] = []
proximo_id: int = 1

@router.get("/", response_model=list[Veiculo])
def listar_veiculos():
    return veiculo_db

@router.get("/{veiculo_id}", response_model=Veiculo)
def obter_veiculo(veiculo_id: int):
    for veiculo in veiculo_db:
        if veiculo["id"] == veiculo_id:
            return veiculo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Veículo não encontrado")


@router.post("/", response_model=Veiculo, status_code=status.HTTP_201_CREATED)
def criar_veiculo(veiculo: VeiculoCreate):
    global proximo_id
    novo_veiculo = veiculo.model_dump()
    novo_veiculo["id"] = proximo_id
    veiculo_db.append(novo_veiculo)
    proximo_id += 1
    return novo_veiculo


@router.put("/{veiculo_id}", response_model=Veiculo)
def atualizar_veiculo(veiculo_id: int, dados: VeiculoCreate):
    for veiculo in veiculo_db:
        if veiculo["id"] == veiculo_id:
            atualizado = dados.model_dump()
            atualizado["id"] = veiculo_id
            veiculo_db[veiculo_db.index(veiculo)] = atualizado
            return atualizado
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Veículo com id {veiculo_id} não encontrado.",
    )   

@router.patch("/{veiculo_id}", response_model=Veiculo)
def atualizar_parcial_veiculo(veiculo_id: int, dados: VeiculoUpdate):
    for veiculo in veiculo_db:
        if veiculo["id"] == veiculo_id:
            campos_enviados = dados.model_dump(exclude_unset=True)
            veiculo.update(campos_enviados)
            return veiculo
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Veículo com id {veiculo_id} não encontrado.",
    )        

@router.delete("/{veiculo_id}", status_code=status.HTTP_204_NO_CONTENT)
def remover_veiculo(veiculo_id: int):
    for veiculo in veiculo_db:
        if veiculo["id"] == veiculo_id:
            veiculo_db.remove(veiculo)
            return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Veículo com id {veiculo_id} não encontrado.",
    )
