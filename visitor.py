from __future__ import annotations
from abc import ABC, abstractmethod


class Relatorio(ABC):
    @abstractmethod
    def accept(self, visitor: RelatorioVisitor) -> str:
        pass


class RelatorioA(Relatorio):
    def accept(self, visitor: RelatorioVisitor) -> str:
        return visitor.exportar_relatorioA(self)


class RelatorioB(Relatorio):
    def accept(self, visitor: RelatorioVisitor) -> str:
        return visitor.exportar_relatorioB(self)


class RelatorioC(Relatorio):
    def accept(self, visitor: RelatorioVisitor) -> str:
        return visitor.exportar_relatorioC(self)


class RelatorioVisitor(ABC):

    @abstractmethod
    def exportar_relatorioA(self, relatorio: RelatorioA) -> str:
        pass

    @abstractmethod
    def exportar_relatorioB(self, relatorio: RelatorioB) -> str:
        pass

    @abstractmethod
    def exportar_relatorioC(self, relatorio: RelatorioC) -> str:
        pass
    
class GeraExtratoPDF(RelatorioVisitor):

    def exportar_relatorioA(self, relatorio: RelatorioA) -> str:
        return ("Gerando PDF do do tipo Relatório A")
    
    def exportar_relatorioB(self, relatorio: RelatorioB) -> str:
        return ("Gerando PDF do do tipo Relatório B")
    
    def exportar_relatorioC(self, relatorio: RelatorioC) -> str:
        return ("Gerando PDF do do tipo Relatório C")
    
class GeraExtratoHTML(RelatorioVisitor):

    def exportar_relatorioA(self, relatorio: RelatorioA) -> str:
        return ("Gerando HTML do do tipo Relatório A")
    
    def exportar_relatorioB(self, relatorio: RelatorioB) -> str:
        return ("Gerando HTML do do tipo Relatório B")
    
    def exportar_relatorioC(self, relatorio: RelatorioC) -> str:
        return ("Gerando HTML do do tipo Relatório C")

class GeraExtratoXLSX(RelatorioVisitor):

    def exportar_relatorioA(self, relatorio: RelatorioA) -> str:
        return ("Gerando XLSX do do tipo Relatório A")
    
    def exportar_relatorioB(self, relatorio: RelatorioB) -> str:
        return ("Gerando XLSX do do tipo Relatório B")
    
    def exportar_relatorioC(self, relatorio: RelatorioC) -> str:
        return ("Gerando XLSX do do tipo Relatório C")
    

relatorios = [RelatorioA(), RelatorioB(), RelatorioC()]

visitor = GeraExtratoPDF()

for r in relatorios:
    print(r.accept(visitor))

visitor2 = GeraExtratoHTML()

for r in relatorios:
    print(r.accept(visitor2))

visitor3 = GeraExtratoXLSX()

for r in relatorios:
    print(r.accept(visitor3))