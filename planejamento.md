Você tem **6h30 disponíveis, das 10h às 16h30**. Considerando o que já fizemos com PennyLane, eu priorizaria **entender circuitos quânticos e executar experimentos em Python**, sem entrar em QML ainda.

Conferi o catálogo atual da IBM. Os cursos abaixo são gratuitos, em inglês, e usam principalmente **Qiskit (Python)**.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum



## **Cursos da IBM — na ordem que recomendo**

## **1**

[**Use a quantum computer today**](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today?utm_source=chatgpt.com)

Comece aqui

5 horas

Curso introdutório e prático. Circuitos, portas, medições, emaranhamento e execução em simulador ou hardware real.

É o mais alinhado ao seu objetivo de hoje.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning



## **2**

[**Basics of quantum information**](https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information?utm_source=chatgpt.com)

15 horas

Estados quânticos, amplitudes, medições, operações com matrizes, múltiplos qubits e emaranhamento.

Aqui você consolida a matemática por trás de H, Z, RY e interferência. É mais teórico.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning



## **3**

[**Variational algorithm design**](https://quantum.cloud.ibm.com/learning/en/courses/variational-algorithm-design?utm_source=chatgpt.com)

8 horas

Algoritmos híbridos quântico-clássicos, circuitos parametrizados e otimização. É o caminho para entender aqueles exemplos de funções que recebem parâmetros.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning



## **4**

[**Quantum machine learning**](https://quantum.cloud.ibm.com/learning/en/courses/quantum-machine-learning?utm_source=chatgpt.com)

10 horas

Codificação de dados, quantum kernels, classificadores variacionais e redes neurais quânticas.

Seu objetivo de especialização, mas não para hoje.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning



## **5**

[**Fundamentals of quantum algorithms**](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms?utm_source=chatgpt.com)

15 horas · Aprofundamento posterior

Deutsch, Grover, Shor e fundamentos da vantagem computacional quântica. Importante, mas pode ficar para depois dos primeiros projetos.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning



## **Seu roteiro de hoje — até 16h30**

| Horário     | Atividade                                                         |
| ----------- | ----------------------------------------------------------------- |
| 10h–11h45   | Curso 1: *Build and run your first quantum program*               |
| 11h45–12h30 | Curso 1: *Quantum mechanics basics*                               |
| 12h30–13h   | Intervalo                                                         |
| 13h–14h15   | Curso 2: *Single systems*, priorizando estados e medições         |
| 14h15–15h45 | Jupyter: experimentar portas H, Z e interferência                 |
| 15h45–16h30 | Reproduzir o circuito, interpretar resultados e revisar conceitos |

Não tentaria completar os cursos. **Seu objetivo é compreender as primeiras lições e executar um circuito sem simplesmente copiar instruções.**

## **O experimento de Python que quero que você domine hoje**

Este é um bom alvo para as 15h:

```
%pip install -q qiskitfrom qiskit import QuantumCircuitfrom qiskit.quantum_info import Statevectorfor portas in ("H", "HH", "HZH"):    qc = QuantumCircuit(1)    for porta in portas:        if porta == "H":            qc.h(0)        elif porta == "Z":            qc.z(0)    estado = Statevector.from_instruction(qc)    print(portas, estado.probabilities_dict())
```

Resultado esperado:

```
H   {'0': 0.5, '1': 0.5}
HH  {'0': 1.0}
HZH {'1': 1.0}
```

Os valores podem apresentar pequenas diferenças de arredondamento.

Quero que você termine o dia sabendo explicar **por que H produz probabilidades de 50%/50%, por que HH retorna a&#x20;**`|0⟩`**&#x20;e por que inserir Z entre as duas Hadamard muda o resultado para&#x20;**`|1⟩`.

Se compreender isso, já terá uma base concreta de superposição, fase relativa e interferência — conceitos que vão reaparecer quando chegarmos ao QML.

**Comece agora por esta lição específica:**

[IBM — Build and run your first quantum program](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program?utm_source=chatgpt.com)

Ela tem um notebook executável e permite começar com um simulador, sem precisar configurar acesso ao hardware da IBM.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://quantum.cloud.ibm.com\&sz=32)

IBM Quantum Learning
