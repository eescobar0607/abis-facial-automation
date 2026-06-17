from pydantic import BaseModel
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


# ─── Request Models ───────────────────────────────────────────────────────────

@dataclass
class ValidacionEstadoRequest:
    guidConv: str
    tipoValidacion: int
    asesor: str
    sede: int
    tipoDoc: str
    numDoc: str
    email: str
    celular: str
    usuario: str
    validarProcesoActivo: bool = True
    nombreCompleto: str = ""
    prefCelular: str = "57"
    procesoWhatsapp: Optional[str] = None


# ─── Response Models ──────────────────────────────────────────────────────────

class LoginResponse(BaseModel):
    accessToken: str
    identityToken: Optional[str] = None
    tokenType: str
    refreshToken: str
    errorDescription: Optional[str] = None
    expiresIn: int


class ValidacionEstadoData(BaseModel):
    procesoConvenioGuid: str
    url: str
    estadoProceso: int
    guidCiudadano: str


class ValidacionEstadoResponse(BaseModel):
    data: ValidacionEstadoData
    code: int
    codeName: str


# ─── ValidarBiometriaV3 ───────────────────────────────────────────────────────

class RespuestaTransaccion(BaseModel):
    isHomologacion: bool
    esExitosa: bool
    errorEntransaccion: Optional[str] = None


class ValidarBiometriaResponse(BaseModel):
    faceRiskDetected: bool
    spoofDetected: bool
    esValido: bool
    resultado: str
    score: float
    scoreRostroDocumento: Optional[float] = None
    comparacionRostroDocumento: bool
    intentos: int
    codigoProceso: Optional[str] = None
    spoofPrediction: str
    spoofPredictionGesto: Optional[str] = None
    code: str
    respuestaTransaccion: RespuestaTransaccion
    procesoConvenioId: int


# ─── GuardarDocumentoAmbasCarasV3 ─────────────────────────────────────────────

class RespuestaTransaccionDocumento(BaseModel):
    """errorEntransaccion llega como lista [] en este endpoint (distinto a ValidarBiometria)."""
    isHomologacion: bool
    esExitosa: bool
    errorEntransaccion: List[Any] = []


class GuardarDocumentoResponse(BaseModel):
    datos: Dict[str, Any]   # estructura interna del documento (OCR, barcode, etc.)
    guidBioAnv: str
    guidBioRev: str
    anvExitoso: bool
    revExitoso: bool
    anvMensaje: str
    revMensaje: str
    respuestaTransaccion: RespuestaTransaccionDocumento


# ─── ConsultarValidacion ──────────────────────────────────────────────────────

@dataclass
class ConsultarValidacionRequest:
    guidConv: str
    procesoConvenioGuid: str
    usuario: str
    clave: str


class BarcodeData(BaseModel):
    numDoc: str
    tipoDoc: str
    primerNombre: str
    segundoNombre: Optional[str] = None
    primerApellido: str
    segundoApellido: Optional[str] = None
    sexo: str
    rh: str
    lugarNacimiento: str
    fechaNacimiento: str
    fechaExpedicion: str
    fechaNacimientoCiu: Optional[str] = None
    fechaExpedicionCiu: Optional[str] = None
    fechaExpiracion: Optional[str] = None
    nacionalidad: str
    lugarExpedicion: str


class ServicioConsulta(BaseModel):
    servicio: str
    tipo: str
    subTipos: str
    score: int
    documentIsValid: Optional[bool] = None
    barcode: Optional[BarcodeData] = None
    fecha: str
    terminado: bool


class ConsultarValidacionData(BaseModel):
    guidConv: str
    procesoConvenioGuid: str
    procesoConvenioId: int
    primerNombre: str
    segundoNombre: Optional[str] = None
    primerApellido: str
    segundoApellido: Optional[str] = None
    sexo: str
    rh: str
    fechaNacimiento: str
    lugarNacimiento: str
    lugarExpedicion: str
    fechaExpedicion: str
    tipoDoc: str
    tipoDocId: int
    numDoc: str
    email: str
    celular: str
    asesor: str
    sede: str
    nombreSede: str
    codigoCliente: str
    estadoProceso: int
    scoreProceso: Optional[float] = None
    aprobado: Optional[bool] = None
    cancelado: bool
    estadoForense: Optional[str] = None
    motivoForense: Optional[str] = None
    motivoOpcionalForense: Optional[str] = None
    observacionesForense: Optional[str] = None
    motivoCancelacion: Optional[str] = None
    estadoDescripcion: str
    motivoId: int
    fuentesAbiertas: Optional[Any] = None
    emailAge: List[Any] = []
    finalizado: bool
    encontradoEnFuente: Optional[bool] = None
    comparacionRostroDocumento: bool
    scoreRostroDocumento: Optional[float] = None
    fechaRegistro: str
    fechaFinalizacion: Optional[str] = None
    particula: str
    servicios: List[ServicioConsulta]


class ConsultarValidacionResponse(BaseModel):
    data: ConsultarValidacionData
    code: int
    codeName: str


# ─── AgreementProcess/find ────────────────────────────────────────────────────

@dataclass
class AgreementProcessFilter:
    numeroDocumento: str
    desde: str
    paisId: int = 1
    tipoDocumentoId: str = "1"
    estadoProceso: str = ""
    convenioId: str = ""
    tipoFecha: str = ""
    hasta: Optional[str] = None
    centralFacial: Optional[bool] = None
    motivoId: int = 0
    tipoProceso: Optional[int] = None
    offset: int = 0


@dataclass
class Paginator:
    page: int = 1
    pageSize: int = 8
    total: int = 0
    pageSizes: List[int] = field(default_factory=list)


@dataclass
class Sorting:
    column: str = "id"
    direction: str = "desc"


@dataclass
class AgreementProcessFindRequest:
    filter: AgreementProcessFilter
    paginator: Paginator = field(default_factory=Paginator)
    sorting: Sorting = field(default_factory=Sorting)
    searchTerm: str = ""


class AgreementProcessItem(BaseModel):
    """Versión reducida: solo los campos usados en aserciones (Pydantic ignora el resto)."""
    guid: str
    numeroDocumento: str
    tipoDocumentoCodigo: str
    convenioId: int
    estadoProceso: int
    aprobado: int
    cancelado: bool
    finalizado: bool
    createdAt: str
    usuario: str


class AgreementProcessFindResponse(BaseModel):
    items: List[AgreementProcessItem]
    total: int
