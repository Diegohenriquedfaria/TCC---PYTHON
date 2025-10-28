#EMPRESA
class Informaçoes:
    def __init__(self,cnpj,nomefantasia,endereço,telefone,fundação,tipoempresa):
        self.cnpj=cnpj
        self.nomefantasia=nomefantasia
        self.endereço=endereço
        self.telefone=telefone
        self.fundação=fundação
        self.tipoempresa=tipoempresa

class FuncionarioBase(Informaçoes):
    Informaçoes.__init__
    def __init__(self,cargo,salario,Tributos_Previdenciarias):
        self.cargo=cargo
        self.salario=salario
        self.Tributos_Previdenciarias=Tributos_Previdenciarias


class Tributos_Federais (Informaçoes):
    Informaçoes.__init__
    def __init__(self,cofins,irpj,csll,ipi,pis):
        self.irpj=irpj
        self.csll=csll
        self.ipi=ipi
        self.pis=pis
        self.cofins=cofins
        
class Tributos_Estaduais(Informaçoes):
    Informaçoes.__init__
    def __init__(self,icms):
        self.icms=icms
        
class Tributos_Municipais(Informaçoes):
    Informaçoes.__init__
    def __init__(self,iss,iptu,tfl):
        self.iss=iss
        self.iptu=iptu
        self.tfl=tfl
       
class Tributos_Previdenciarias:
    def __init__(self,inss,fgts):
        self.inss=inss
        self.fgts=fgts
       
class Administraçao(FuncionarioBase):
     FuncionarioBase.__init__
     Informaçoes.__init__
     def __init__(self,planejamentoestrategico,gestaoderecursos,tomadadedecisao,gestaodeequipe,comunicaçaointerna,gestaoderiscos,conhecimentoslegal,controledocumentaçao):
        self.planejamentoestrategico=planejamentoestrategico
        self.gestaoderecursos=gestaoderecursos
        self.tomadadedecisao=tomadadedecisao
        self.gestaodeequipe=gestaodeequipe
        self.comunicaçaointerna=comunicaçaointerna
        self.gestaoderiscos=gestaoderiscos
        self.conhecimentoslegal=conhecimentoslegal
        self.controledocumentaçao=controledocumentaçao
       
class Financeiro(FuncionarioBase):
    FuncionarioBase.__init__
    Informaçoes.__init__
    def __init__(self,gestaoorçamentaria,gestaodefluxodecaixa,contabilidade,gestaodeinvestimentos,controlecustos,relatorio,gestaotributos):
        self.gestaoorçamentaria=gestaoorçamentaria
        self.gestaodefluxodecaixa=gestaodefluxodecaixa
        self.contabilidade=contabilidade
        self.gestaodeinvestimentos=gestaodeinvestimentos
        self.controlecustos=controlecustos
        self.relatorio=relatorio
        self.gestaotributos=gestaotributos

class Operacional(FuncionarioBase):
    FuncionarioBase.__init__
    Informaçoes.__init__
    def __init__(self,gestaodeproduçao,controledequalidade,logisticainterna,segurançanotrabalho,execuçaodeprocessos):
        self.gestaodeproduçao=gestaodeproduçao
        self.controledequalidade=controledequalidade
        self.logisticainterna=logisticainterna
        self.segurançanotrabalho=segurançanotrabalho
        self.execuçaodeprocessos=execuçaodeprocessos

class Comercial(FuncionarioBase):
    FuncionarioBase.__init__
    Informaçoes.__init__
    def __init__(self,gestaodevendas,relacionamentoclientes,negociaçao,fechamento,analisedemercado):
        self.gestaodevendas=gestaodevendas
        self.relacionamentosclientes=relacionamentoclientes
        self.negociaçao=negociaçao
        self.fechamento=fechamento
        self.analisedemercado=analisedemercado


        



