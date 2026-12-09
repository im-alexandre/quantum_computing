# Básico de mecânica quântica

## Superposição
- Não podemos observar diretamente a superposição. Na prática é uma descrição matemática do estado quântico que nos permite calcular as probabilidades dos possíveis resultados de um qbit.
- Diferentemente das correlações clássicas, a superposição permite que diferentes elementos (distribuições) **interfiram** em outras, como ondas que podem amplificar ou anular outras.
  > Exemplo: A interferência permite que circuitos quânticos produzam padrões de geração de resultados.

## Estados quânticos e circuitos
- Um estado quântico é representado por um vetor, onde cada posição é representada por um possível valor de medição.
  > Exemplo, 2 qubits entrelaçados "idealmente" possuem os seguintes valores, acompanhados das probabilidades:
    - |00⟩ -> P(|00⟩) = 0,5
    - |01⟩ -> P(|01⟩) = 0
    - |10⟩ -> P(|10⟩) = 0
    - |11⟩ -> P(|11⟩) = 0,5
  > Isto se deve ao fato de que, se há entrelaçamento, os qubits não podem discordar.


- Os coeficientes, portas e operadores de um circuito podem dizer a distribuição dos resultados gerados.
- A medição é quando verificamos o estado quântico real, o que desfaz a superposição. 
- Para verificarmos a real distribuição, precisamos de um número adequado de medições (shots) para verificar o comportamento real do circuito.

## Gates
- Gates são representados por matrizes. Eles são utilizados para agir em um estado quântico transformando o vetor do estado em um novo vetor.
- Gates são sempre reversíveis, de forma que sempre há um gate que desfaz o efeito do gate aplicado.
- Isso não quer dizer que a **MEDIÇÃO** é reversível.
- Gates não modificam o tamanho do vetor. Apenas rotacionam os vetores, mantendo tamanho

### Multiplicação de matrizes (Cálculo do gate):

- As matrizes são sempre quadradas, com dimensão igual às possíveis saídas do vetor (estado quântico) no qual serão aplicadas.

---
#### Exemplo:
  - Para calcular o Gate de HADAMAD (superposição) é realizado o seguinte cálculo:

      $$
      H|0\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}\begin{pmatrix}1\\ 0\end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix}1\\ 1\end{pmatrix} \checkmark
      $$

      $$
      H|1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}\begin{pmatrix}0\\ 1\end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix}1\\ -1\end{pmatrix} \checkmark
      $$
---


