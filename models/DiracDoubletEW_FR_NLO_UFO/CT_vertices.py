# This file was automatically created by FeynRules 2.3.49
# Mathematica version: 15.0.1 for Linux x86 (64-bit) (July 2, 2026)
# Date: Thu 3 Dec 2026 14:43:16


from object_library import all_vertices, all_CTvertices, Vertex, CTVertex
import particles as P
import CT_couplings as C
import lorentz as L


V_1 = CTVertex(name = 'V_1',
               type = 'R2',
               particles = [ P.g, P.g, P.g ],
               color = [ 'f(1,2,3)' ],
               lorentz = [ L.VVV1, L.VVV2, L.VVV4, L.VVV6, L.VVV7, L.VVV8 ],
               loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.t], [P.u] ], [ [P.g] ] ],
               couplings = {(0,0,0):C.R2GC_217_54,(0,0,1):C.R2GC_217_55,(0,1,0):C.R2GC_220_56,(0,1,1):C.R2GC_220_57,(0,2,0):C.R2GC_220_56,(0,2,1):C.R2GC_220_57,(0,3,0):C.R2GC_217_54,(0,3,1):C.R2GC_217_55,(0,4,0):C.R2GC_217_54,(0,4,1):C.R2GC_217_55,(0,5,0):C.R2GC_220_56,(0,5,1):C.R2GC_220_57})

V_2 = CTVertex(name = 'V_2',
               type = 'R2',
               particles = [ P.g, P.g, P.g, P.g ],
               color = [ 'd(-1,1,3)*d(-1,2,4)', 'd(-1,1,3)*f(-1,2,4)', 'd(-1,1,4)*d(-1,2,3)', 'd(-1,1,4)*f(-1,2,3)', 'd(-1,2,3)*f(-1,1,4)', 'd(-1,2,4)*f(-1,1,3)', 'f(-1,1,2)*f(-1,3,4)', 'f(-1,1,3)*f(-1,2,4)', 'f(-1,1,4)*f(-1,2,3)', 'Identity(1,2)*Identity(3,4)', 'Identity(1,3)*Identity(2,4)', 'Identity(1,4)*Identity(2,3)' ],
               lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
               loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.t], [P.u] ], [ [P.g] ] ],
               couplings = {(2,0,0):C.R2GC_184_32,(2,0,1):C.R2GC_184_33,(0,0,0):C.R2GC_184_32,(0,0,1):C.R2GC_184_33,(4,0,0):C.R2GC_182_28,(4,0,1):C.R2GC_182_29,(3,0,0):C.R2GC_182_28,(3,0,1):C.R2GC_182_29,(8,0,0):C.R2GC_183_30,(8,0,1):C.R2GC_183_31,(6,0,0):C.R2GC_187_37,(6,0,1):C.R2GC_227_63,(7,0,0):C.R2GC_188_39,(7,0,1):C.R2GC_226_62,(5,0,0):C.R2GC_182_28,(5,0,1):C.R2GC_182_29,(1,0,0):C.R2GC_182_28,(1,0,1):C.R2GC_182_29,(11,0,0):C.R2GC_186_35,(11,0,1):C.R2GC_186_36,(10,0,0):C.R2GC_186_35,(10,0,1):C.R2GC_186_36,(9,0,1):C.R2GC_185_34,(2,1,0):C.R2GC_184_32,(2,1,1):C.R2GC_184_33,(0,1,0):C.R2GC_184_32,(0,1,1):C.R2GC_184_33,(4,1,0):C.R2GC_182_28,(4,1,1):C.R2GC_182_29,(3,1,0):C.R2GC_182_28,(3,1,1):C.R2GC_182_29,(8,1,0):C.R2GC_183_30,(8,1,1):C.R2GC_228_64,(6,1,0):C.R2GC_223_58,(6,1,1):C.R2GC_223_59,(7,1,0):C.R2GC_188_39,(7,1,1):C.R2GC_188_40,(5,1,0):C.R2GC_182_28,(5,1,1):C.R2GC_182_29,(1,1,0):C.R2GC_182_28,(1,1,1):C.R2GC_182_29,(11,1,0):C.R2GC_186_35,(11,1,1):C.R2GC_186_36,(10,1,0):C.R2GC_186_35,(10,1,1):C.R2GC_186_36,(9,1,1):C.R2GC_185_34,(0,2,0):C.R2GC_184_32,(0,2,1):C.R2GC_184_33,(2,2,0):C.R2GC_184_32,(2,2,1):C.R2GC_184_33,(5,2,0):C.R2GC_182_28,(5,2,1):C.R2GC_182_29,(1,2,0):C.R2GC_182_28,(1,2,1):C.R2GC_182_29,(7,2,0):C.R2GC_224_60,(7,2,1):C.R2GC_184_33,(4,2,0):C.R2GC_182_28,(4,2,1):C.R2GC_182_29,(3,2,0):C.R2GC_182_28,(3,2,1):C.R2GC_182_29,(8,2,0):C.R2GC_183_30,(8,2,1):C.R2GC_225_61,(6,2,0):C.R2GC_187_37,(6,2,1):C.R2GC_187_38,(11,2,0):C.R2GC_186_35,(11,2,1):C.R2GC_186_36,(10,2,0):C.R2GC_186_35,(10,2,1):C.R2GC_186_36,(9,2,1):C.R2GC_185_34})

V_3 = CTVertex(name = 'V_3',
               type = 'R2',
               particles = [ P.t__tilde__, P.b, P.G__plus__ ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFS5 ],
               loop_particles = [ [ [P.b, P.g, P.t] ] ],
               couplings = {(0,0,0):C.R2GC_240_71})

V_4 = CTVertex(name = 'V_4',
               type = 'R2',
               particles = [ P.b__tilde__, P.t, P.G__minus__ ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFS3 ],
               loop_particles = [ [ [P.b, P.g, P.t] ] ],
               couplings = {(0,0,0):C.R2GC_238_69})

V_5 = CTVertex(name = 'V_5',
               type = 'R2',
               particles = [ P.t__tilde__, P.t, P.G0 ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFS1 ],
               loop_particles = [ [ [P.g, P.t] ] ],
               couplings = {(0,0,0):C.R2GC_236_67})

V_6 = CTVertex(name = 'V_6',
               type = 'R2',
               particles = [ P.t__tilde__, P.t, P.H ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFS2 ],
               loop_particles = [ [ [P.g, P.t] ] ],
               couplings = {(0,0,0):C.R2GC_237_68})

V_7 = CTVertex(name = 'V_7',
               type = 'R2',
               particles = [ P.u__tilde__, P.u, P.a ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFV1 ],
               loop_particles = [ [ [P.g, P.u] ] ],
               couplings = {(0,0,0):C.R2GC_148_5})

V_8 = CTVertex(name = 'V_8',
               type = 'R2',
               particles = [ P.c__tilde__, P.c, P.a ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFV1 ],
               loop_particles = [ [ [P.c, P.g] ] ],
               couplings = {(0,0,0):C.R2GC_148_5})

V_9 = CTVertex(name = 'V_9',
               type = 'R2',
               particles = [ P.t__tilde__, P.t, P.a ],
               color = [ 'Identity(1,2)' ],
               lorentz = [ L.FFV1 ],
               loop_particles = [ [ [P.g, P.t] ] ],
               couplings = {(0,0,0):C.R2GC_148_5})

V_10 = CTVertex(name = 'V_10',
                type = 'R2',
                particles = [ P.d__tilde__, P.d, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_150_7})

V_11 = CTVertex(name = 'V_11',
                type = 'R2',
                particles = [ P.s__tilde__, P.s, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_150_7})

V_12 = CTVertex(name = 'V_12',
                type = 'R2',
                particles = [ P.b__tilde__, P.b, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_150_7})

V_13 = CTVertex(name = 'V_13',
                type = 'R2',
                particles = [ P.u__tilde__, P.u, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.g, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_14 = CTVertex(name = 'V_14',
                type = 'R2',
                particles = [ P.c__tilde__, P.c, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.c, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_15 = CTVertex(name = 'V_15',
                type = 'R2',
                particles = [ P.t__tilde__, P.t, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_16 = CTVertex(name = 'V_16',
                type = 'R2',
                particles = [ P.d__tilde__, P.d, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_17 = CTVertex(name = 'V_17',
                type = 'R2',
                particles = [ P.s__tilde__, P.s, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_18 = CTVertex(name = 'V_18',
                type = 'R2',
                particles = [ P.b__tilde__, P.b, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_192_42})

V_19 = CTVertex(name = 'V_19',
                type = 'R2',
                particles = [ P.d__tilde__, P.u, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.d, P.g, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_211_47})

V_20 = CTVertex(name = 'V_20',
                type = 'R2',
                particles = [ P.s__tilde__, P.u, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.g, P.s, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_213_49})

V_21 = CTVertex(name = 'V_21',
                type = 'R2',
                particles = [ P.d__tilde__, P.c, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_207_43})

V_22 = CTVertex(name = 'V_22',
                type = 'R2',
                particles = [ P.s__tilde__, P.c, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_209_45})

V_23 = CTVertex(name = 'V_23',
                type = 'R2',
                particles = [ P.b__tilde__, P.t, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.b, P.g, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_233_66})

V_24 = CTVertex(name = 'V_24',
                type = 'R2',
                particles = [ P.u__tilde__, P.d, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.d, P.g, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_212_48})

V_25 = CTVertex(name = 'V_25',
                type = 'R2',
                particles = [ P.c__tilde__, P.d, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_208_44})

V_26 = CTVertex(name = 'V_26',
                type = 'R2',
                particles = [ P.u__tilde__, P.s, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.g, P.s, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_214_50})

V_27 = CTVertex(name = 'V_27',
                type = 'R2',
                particles = [ P.c__tilde__, P.s, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_210_46})

V_28 = CTVertex(name = 'V_28',
                type = 'R2',
                particles = [ P.t__tilde__, P.b, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.b, P.g, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_239_70})

V_29 = CTVertex(name = 'V_29',
                type = 'R2',
                particles = [ P.u__tilde__, P.u, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.g, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_164_22,(0,1,0):C.R2GC_149_6})

V_30 = CTVertex(name = 'V_30',
                type = 'R2',
                particles = [ P.c__tilde__, P.c, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.c, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_164_22,(0,1,0):C.R2GC_149_6})

V_31 = CTVertex(name = 'V_31',
                type = 'R2',
                particles = [ P.t__tilde__, P.t, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_164_22,(0,1,0):C.R2GC_149_6})

V_32 = CTVertex(name = 'V_32',
                type = 'R2',
                particles = [ P.d__tilde__, P.d, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_163_21,(0,1,0):C.R2GC_147_4})

V_33 = CTVertex(name = 'V_33',
                type = 'R2',
                particles = [ P.s__tilde__, P.s, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_163_21,(0,1,0):C.R2GC_147_4})

V_34 = CTVertex(name = 'V_34',
                type = 'R2',
                particles = [ P.b__tilde__, P.b, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_163_21,(0,1,0):C.R2GC_147_4})

V_35 = CTVertex(name = 'V_35',
                type = 'R2',
                particles = [ P.u__tilde__, P.u ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1 ],
                loop_particles = [ [ [P.g, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_189_41})

V_36 = CTVertex(name = 'V_36',
                type = 'R2',
                particles = [ P.c__tilde__, P.c ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1 ],
                loop_particles = [ [ [P.c, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_189_41})

V_37 = CTVertex(name = 'V_37',
                type = 'R2',
                particles = [ P.t__tilde__, P.t ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF2, L.FF3, L.FF4, L.FF5 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_232_65,(0,2,0):C.R2GC_232_65,(0,1,0):C.R2GC_189_41,(0,3,0):C.R2GC_189_41})

V_38 = CTVertex(name = 'V_38',
                type = 'R2',
                particles = [ P.d__tilde__, P.d ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_189_41})

V_39 = CTVertex(name = 'V_39',
                type = 'R2',
                particles = [ P.s__tilde__, P.s ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.R2GC_189_41})

V_40 = CTVertex(name = 'V_40',
                type = 'R2',
                particles = [ P.b__tilde__, P.b ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.R2GC_189_41})

V_41 = CTVertex(name = 'V_41',
                type = 'R2',
                particles = [ P.g, P.g ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VV1, L.VV2, L.VV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.t], [P.u] ], [ [P.g] ], [ [P.t] ] ],
                couplings = {(0,0,1):C.R2GC_216_53,(0,1,2):C.R2GC_144_1,(0,2,0):C.R2GC_215_51,(0,2,1):C.R2GC_215_52})

V_42 = CTVertex(name = 'V_42',
                type = 'R2',
                particles = [ P.g, P.g, P.H ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVS1 ],
                loop_particles = [ [ [P.t] ] ],
                couplings = {(0,0,0):C.R2GC_145_2})

V_43 = CTVertex(name = 'V_43',
                type = 'R2',
                particles = [ P.a, P.g, P.g, P.Z ],
                color = [ 'Identity(2,3)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.d], [P.s] ], [ [P.c], [P.t], [P.u] ] ],
                couplings = {(0,0,0):C.R2GC_159_13,(0,0,1):C.R2GC_159_14,(0,1,0):C.R2GC_159_13,(0,1,1):C.R2GC_159_14,(0,2,0):C.R2GC_159_13,(0,2,1):C.R2GC_159_14})

V_44 = CTVertex(name = 'V_44',
                type = 'R2',
                particles = [ P.g, P.g, P.Z, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.d], [P.s] ], [ [P.c], [P.t], [P.u] ] ],
                couplings = {(0,0,0):C.R2GC_162_19,(0,0,1):C.R2GC_162_20,(0,1,0):C.R2GC_162_19,(0,1,1):C.R2GC_162_20,(0,2,0):C.R2GC_162_19,(0,2,1):C.R2GC_162_20})

V_45 = CTVertex(name = 'V_45',
                type = 'R2',
                particles = [ P.g, P.g, P.W__minus__, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b, P.t] ], [ [P.c, P.d] ], [ [P.c, P.s] ], [ [P.d, P.u] ], [ [P.s, P.u] ] ],
                couplings = {(0,0,0):C.R2GC_168_23,(0,0,1):C.R2GC_168_24,(0,0,2):C.R2GC_168_25,(0,0,3):C.R2GC_168_26,(0,0,4):C.R2GC_168_27,(0,1,0):C.R2GC_168_23,(0,1,1):C.R2GC_168_24,(0,1,2):C.R2GC_168_25,(0,1,3):C.R2GC_168_26,(0,1,4):C.R2GC_168_27,(0,2,0):C.R2GC_168_23,(0,2,1):C.R2GC_168_24,(0,2,2):C.R2GC_168_25,(0,2,3):C.R2GC_168_26,(0,2,4):C.R2GC_168_27})

V_46 = CTVertex(name = 'V_46',
                type = 'R2',
                particles = [ P.a, P.a, P.g, P.g ],
                color = [ 'Identity(3,4)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.d], [P.s] ], [ [P.c], [P.t], [P.u] ] ],
                couplings = {(0,0,0):C.R2GC_157_9,(0,0,1):C.R2GC_157_10,(0,1,0):C.R2GC_157_9,(0,1,1):C.R2GC_157_10,(0,2,0):C.R2GC_157_9,(0,2,1):C.R2GC_157_10})

V_47 = CTVertex(name = 'V_47',
                type = 'R2',
                particles = [ P.g, P.g, P.g, P.Z ],
                color = [ 'd(1,2,3)', 'f(1,2,3)' ],
                lorentz = [ L.VVVV1, L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.d], [P.s] ], [ [P.c], [P.t], [P.u] ] ],
                couplings = {(1,0,0):C.R2GC_161_17,(1,0,1):C.R2GC_161_18,(0,1,0):C.R2GC_160_15,(0,1,1):C.R2GC_160_16,(0,2,0):C.R2GC_160_15,(0,2,1):C.R2GC_160_16,(0,3,0):C.R2GC_160_15,(0,3,1):C.R2GC_160_16})

V_48 = CTVertex(name = 'V_48',
                type = 'R2',
                particles = [ P.a, P.g, P.g, P.g ],
                color = [ 'd(2,3,4)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.d], [P.s] ], [ [P.c], [P.t], [P.u] ] ],
                couplings = {(0,0,0):C.R2GC_158_11,(0,0,1):C.R2GC_158_12,(0,1,0):C.R2GC_158_11,(0,1,1):C.R2GC_158_12,(0,2,0):C.R2GC_158_11,(0,2,1):C.R2GC_158_12})

V_49 = CTVertex(name = 'V_49',
                type = 'R2',
                particles = [ P.g, P.g, P.H, P.H ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVSS1 ],
                loop_particles = [ [ [P.t] ] ],
                couplings = {(0,0,0):C.R2GC_146_3})

V_50 = CTVertex(name = 'V_50',
                type = 'R2',
                particles = [ P.g, P.g, P.G0, P.G0 ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVSS1 ],
                loop_particles = [ [ [P.t] ] ],
                couplings = {(0,0,0):C.R2GC_146_3})

V_51 = CTVertex(name = 'V_51',
                type = 'R2',
                particles = [ P.g, P.g, P.G__minus__, P.G__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VVSS1 ],
                loop_particles = [ [ [P.b, P.t] ] ],
                couplings = {(0,0,0):C.R2GC_153_8})

V_52 = CTVertex(name = 'V_52',
                type = 'UV',
                particles = [ P.g, P.g, P.g ],
                color = [ 'f(1,2,3)' ],
                lorentz = [ L.VVV1, L.VVV2, L.VVV3, L.VVV4, L.VVV5, L.VVV6, L.VVV7, L.VVV8 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.g] ], [ [P.ghG] ], [ [P.t] ] ],
                couplings = {(0,0,0):C.UVGC_217_47,(0,0,1):C.UVGC_217_48,(0,0,2):C.UVGC_181_8,(0,0,3):C.UVGC_217_49,(0,1,0):C.UVGC_220_54,(0,1,1):C.UVGC_220_55,(0,1,2):C.UVGC_220_56,(0,1,3):C.UVGC_220_57,(0,3,0):C.UVGC_220_54,(0,3,1):C.UVGC_222_60,(0,3,2):C.UVGC_180_6,(0,3,3):C.UVGC_220_57,(0,5,0):C.UVGC_217_47,(0,5,1):C.UVGC_219_52,(0,5,2):C.UVGC_219_53,(0,5,3):C.UVGC_217_49,(0,6,0):C.UVGC_217_47,(0,6,1):C.UVGC_218_50,(0,6,2):C.UVGC_218_51,(0,6,3):C.UVGC_217_49,(0,7,0):C.UVGC_220_54,(0,7,1):C.UVGC_221_58,(0,7,2):C.UVGC_221_59,(0,7,3):C.UVGC_220_57,(0,2,1):C.UVGC_180_5,(0,2,2):C.UVGC_180_6,(0,4,1):C.UVGC_181_7,(0,4,2):C.UVGC_181_8})

V_53 = CTVertex(name = 'V_53',
                type = 'UV',
                particles = [ P.g, P.g, P.g, P.g ],
                color = [ 'd(-1,1,3)*d(-1,2,4)', 'd(-1,1,3)*f(-1,2,4)', 'd(-1,1,4)*d(-1,2,3)', 'd(-1,1,4)*f(-1,2,3)', 'd(-1,2,3)*f(-1,1,4)', 'd(-1,2,4)*f(-1,1,3)', 'f(-1,1,2)*f(-1,3,4)', 'f(-1,1,3)*f(-1,2,4)', 'f(-1,1,4)*f(-1,2,3)', 'Identity(1,2)*Identity(3,4)', 'Identity(1,3)*Identity(2,4)', 'Identity(1,4)*Identity(2,3)' ],
                lorentz = [ L.VVVV2, L.VVVV3, L.VVVV4 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.t], [P.u] ], [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.g] ], [ [P.ghG] ], [ [P.t] ] ],
                couplings = {(2,0,2):C.UVGC_183_12,(2,0,3):C.UVGC_183_11,(0,0,2):C.UVGC_183_12,(0,0,3):C.UVGC_183_11,(4,0,2):C.UVGC_182_9,(4,0,3):C.UVGC_182_10,(3,0,2):C.UVGC_182_9,(3,0,3):C.UVGC_182_10,(8,0,2):C.UVGC_183_11,(8,0,3):C.UVGC_183_12,(6,0,1):C.UVGC_226_70,(6,0,2):C.UVGC_227_74,(6,0,3):C.UVGC_227_75,(6,0,4):C.UVGC_226_73,(7,0,1):C.UVGC_226_70,(7,0,2):C.UVGC_226_71,(7,0,3):C.UVGC_226_72,(7,0,4):C.UVGC_226_73,(5,0,2):C.UVGC_182_9,(5,0,3):C.UVGC_182_10,(1,0,2):C.UVGC_182_9,(1,0,3):C.UVGC_182_10,(11,0,2):C.UVGC_186_15,(11,0,3):C.UVGC_186_16,(10,0,2):C.UVGC_186_15,(10,0,3):C.UVGC_186_16,(9,0,2):C.UVGC_185_13,(9,0,3):C.UVGC_185_14,(2,1,2):C.UVGC_183_12,(2,1,3):C.UVGC_183_11,(0,1,2):C.UVGC_183_12,(0,1,3):C.UVGC_183_11,(4,1,2):C.UVGC_182_9,(4,1,3):C.UVGC_182_10,(3,1,2):C.UVGC_182_9,(3,1,3):C.UVGC_182_10,(8,1,1):C.UVGC_228_76,(8,1,2):C.UVGC_228_77,(8,1,3):C.UVGC_228_78,(8,1,4):C.UVGC_228_79,(6,1,2):C.UVGC_223_61,(6,1,3):C.UVGC_223_62,(6,1,4):C.UVGC_223_63,(7,1,0):C.UVGC_187_17,(7,1,2):C.UVGC_188_19,(7,1,3):C.UVGC_188_20,(5,1,2):C.UVGC_182_9,(5,1,3):C.UVGC_182_10,(1,1,2):C.UVGC_182_9,(1,1,3):C.UVGC_182_10,(11,1,2):C.UVGC_186_15,(11,1,3):C.UVGC_186_16,(10,1,2):C.UVGC_186_15,(10,1,3):C.UVGC_186_16,(9,1,2):C.UVGC_185_13,(9,1,3):C.UVGC_185_14,(0,2,2):C.UVGC_183_12,(0,2,3):C.UVGC_183_11,(2,2,2):C.UVGC_183_12,(2,2,3):C.UVGC_183_11,(5,2,2):C.UVGC_182_9,(5,2,3):C.UVGC_182_10,(1,2,2):C.UVGC_182_9,(1,2,3):C.UVGC_182_10,(7,2,2):C.UVGC_224_64,(7,2,3):C.UVGC_224_65,(7,2,4):C.UVGC_223_63,(4,2,2):C.UVGC_182_9,(4,2,3):C.UVGC_182_10,(3,2,2):C.UVGC_182_9,(3,2,3):C.UVGC_182_10,(8,2,1):C.UVGC_225_66,(8,2,2):C.UVGC_225_67,(8,2,3):C.UVGC_225_68,(8,2,4):C.UVGC_225_69,(6,2,0):C.UVGC_187_17,(6,2,2):C.UVGC_187_18,(6,2,3):C.UVGC_185_13,(11,2,2):C.UVGC_186_15,(11,2,3):C.UVGC_186_16,(10,2,2):C.UVGC_186_15,(10,2,3):C.UVGC_186_16,(9,2,2):C.UVGC_185_13,(9,2,3):C.UVGC_185_14})

V_54 = CTVertex(name = 'V_54',
                type = 'UV',
                particles = [ P.t__tilde__, P.b, P.G__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFS5 ],
                loop_particles = [ [ [P.b, P.g] ], [ [P.b, P.g, P.t] ], [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_240_97,(0,0,2):C.UVGC_240_98,(0,0,1):C.UVGC_240_99})

V_55 = CTVertex(name = 'V_55',
                type = 'UV',
                particles = [ P.b__tilde__, P.t, P.G__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFS3 ],
                loop_particles = [ [ [P.b, P.g] ], [ [P.b, P.g, P.t] ], [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_238_91,(0,0,2):C.UVGC_238_92,(0,0,1):C.UVGC_238_93})

V_56 = CTVertex(name = 'V_56',
                type = 'UV',
                particles = [ P.t__tilde__, P.t, P.G0 ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFS1 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_236_89})

V_57 = CTVertex(name = 'V_57',
                type = 'UV',
                particles = [ P.t__tilde__, P.t, P.H ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFS2 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_237_90})

V_58 = CTVertex(name = 'V_58',
                type = 'UV',
                particles = [ P.u__tilde__, P.u, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV4 ],
                loop_particles = [ [ [P.g, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_172_3})

V_59 = CTVertex(name = 'V_59',
                type = 'UV',
                particles = [ P.c__tilde__, P.c, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV4 ],
                loop_particles = [ [ [P.c, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_172_3})

V_60 = CTVertex(name = 'V_60',
                type = 'UV',
                particles = [ P.t__tilde__, P.t, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV5, L.FFV6 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,1,0):C.UVGC_172_3,(0,0,0):C.UVGC_230_81})

V_61 = CTVertex(name = 'V_61',
                type = 'UV',
                particles = [ P.d__tilde__, P.d, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV4 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_174_4})

V_62 = CTVertex(name = 'V_62',
                type = 'UV',
                particles = [ P.s__tilde__, P.s, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.UVGC_174_4,(0,1,0):C.UVGC_170_2,(0,2,0):C.UVGC_170_2})

V_63 = CTVertex(name = 'V_63',
                type = 'UV',
                particles = [ P.b__tilde__, P.b, P.a ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_174_4,(0,1,0):C.UVGC_170_2,(0,2,0):C.UVGC_170_2})

V_64 = CTVertex(name = 'V_64',
                type = 'UV',
                particles = [ P.u__tilde__, P.u, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.g] ], [ [P.ghG] ], [ [P.g, P.u] ] ],
                couplings = {(0,0,3):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,1):C.UVGC_191_23,(0,1,2):C.UVGC_191_24,(0,1,3):C.UVGC_191_25,(0,2,0):C.UVGC_191_22,(0,2,1):C.UVGC_191_23,(0,2,2):C.UVGC_191_24,(0,2,3):C.UVGC_191_25})

V_65 = CTVertex(name = 'V_65',
                type = 'UV',
                particles = [ P.c__tilde__, P.c, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.c, P.g] ], [ [P.g] ], [ [P.ghG] ] ],
                couplings = {(0,0,1):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,2):C.UVGC_191_23,(0,1,3):C.UVGC_191_24,(0,1,1):C.UVGC_191_25,(0,2,0):C.UVGC_191_22,(0,2,2):C.UVGC_191_23,(0,2,3):C.UVGC_191_24,(0,2,1):C.UVGC_191_25})

V_66 = CTVertex(name = 'V_66',
                type = 'UV',
                particles = [ P.t__tilde__, P.t, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.g] ], [ [P.ghG] ], [ [P.g, P.t] ] ],
                couplings = {(0,0,3):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,1):C.UVGC_191_23,(0,1,2):C.UVGC_191_24,(0,1,3):C.UVGC_231_82,(0,2,0):C.UVGC_191_22,(0,2,1):C.UVGC_191_23,(0,2,2):C.UVGC_191_24,(0,2,3):C.UVGC_231_82})

V_67 = CTVertex(name = 'V_67',
                type = 'UV',
                particles = [ P.d__tilde__, P.d, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.d, P.g] ], [ [P.g] ], [ [P.ghG] ] ],
                couplings = {(0,0,1):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,2):C.UVGC_191_23,(0,1,3):C.UVGC_191_24,(0,1,1):C.UVGC_191_25,(0,2,0):C.UVGC_191_22,(0,2,2):C.UVGC_191_23,(0,2,3):C.UVGC_191_24,(0,2,1):C.UVGC_191_25})

V_68 = CTVertex(name = 'V_68',
                type = 'UV',
                particles = [ P.s__tilde__, P.s, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.g] ], [ [P.ghG] ], [ [P.g, P.s] ] ],
                couplings = {(0,0,3):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,1):C.UVGC_191_23,(0,1,2):C.UVGC_191_24,(0,1,3):C.UVGC_191_25,(0,2,0):C.UVGC_191_22,(0,2,1):C.UVGC_191_23,(0,2,2):C.UVGC_191_24,(0,2,3):C.UVGC_191_25})

V_69 = CTVertex(name = 'V_69',
                type = 'UV',
                particles = [ P.b__tilde__, P.b, P.g ],
                color = [ 'T(3,2,1)' ],
                lorentz = [ L.FFV1, L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.b], [P.c], [P.d], [P.s], [P.u] ], [ [P.b, P.g] ], [ [P.g] ], [ [P.ghG] ] ],
                couplings = {(0,0,1):C.UVGC_192_26,(0,1,0):C.UVGC_191_22,(0,1,2):C.UVGC_191_23,(0,1,3):C.UVGC_191_24,(0,1,1):C.UVGC_191_25,(0,2,0):C.UVGC_191_22,(0,2,2):C.UVGC_191_23,(0,2,3):C.UVGC_191_24,(0,2,1):C.UVGC_191_25})

V_70 = CTVertex(name = 'V_70',
                type = 'UV',
                particles = [ P.d__tilde__, P.u, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.d, P.g], [P.g, P.u] ], [ [P.d, P.g, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_211_35,(0,0,1):C.UVGC_211_36})

V_71 = CTVertex(name = 'V_71',
                type = 'UV',
                particles = [ P.s__tilde__, P.u, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.g, P.s], [P.g, P.u] ], [ [P.g, P.s, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_213_39,(0,0,1):C.UVGC_213_40})

V_72 = CTVertex(name = 'V_72',
                type = 'UV',
                particles = [ P.d__tilde__, P.c, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.d, P.g] ], [ [P.c, P.g], [P.d, P.g] ] ],
                couplings = {(0,0,1):C.UVGC_207_27,(0,0,0):C.UVGC_207_28})

V_73 = CTVertex(name = 'V_73',
                type = 'UV',
                particles = [ P.s__tilde__, P.c, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.g], [P.g, P.s] ], [ [P.c, P.g, P.s] ] ],
                couplings = {(0,0,0):C.UVGC_209_31,(0,0,1):C.UVGC_209_32})

V_74 = CTVertex(name = 'V_74',
                type = 'UV',
                particles = [ P.b__tilde__, P.t, P.W__minus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.b, P.g] ], [ [P.b, P.g, P.t] ], [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_233_84,(0,0,2):C.UVGC_233_85,(0,0,1):C.UVGC_233_86})

V_75 = CTVertex(name = 'V_75',
                type = 'UV',
                particles = [ P.u__tilde__, P.d, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.d, P.g], [P.g, P.u] ], [ [P.d, P.g, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_212_37,(0,0,1):C.UVGC_212_38})

V_76 = CTVertex(name = 'V_76',
                type = 'UV',
                particles = [ P.c__tilde__, P.d, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.d, P.g] ], [ [P.c, P.g], [P.d, P.g] ] ],
                couplings = {(0,0,1):C.UVGC_208_29,(0,0,0):C.UVGC_208_30})

V_77 = CTVertex(name = 'V_77',
                type = 'UV',
                particles = [ P.u__tilde__, P.s, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.g, P.s], [P.g, P.u] ], [ [P.g, P.s, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_214_41,(0,0,1):C.UVGC_214_42})

V_78 = CTVertex(name = 'V_78',
                type = 'UV',
                particles = [ P.c__tilde__, P.s, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.c, P.g], [P.g, P.s] ], [ [P.c, P.g, P.s] ] ],
                couplings = {(0,0,0):C.UVGC_210_33,(0,0,1):C.UVGC_210_34})

V_79 = CTVertex(name = 'V_79',
                type = 'UV',
                particles = [ P.t__tilde__, P.b, P.W__plus__ ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2 ],
                loop_particles = [ [ [P.b, P.g] ], [ [P.b, P.g, P.t] ], [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_239_94,(0,0,2):C.UVGC_239_95,(0,0,1):C.UVGC_239_96})

V_80 = CTVertex(name = 'V_80',
                type = 'UV',
                particles = [ P.t__tilde__, P.t, P.Z ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FFV2, L.FFV3 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_234_87,(0,1,0):C.UVGC_235_88})

V_81 = CTVertex(name = 'V_81',
                type = 'UV',
                particles = [ P.u__tilde__, P.u ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1, L.FF3, L.FF5 ],
                loop_particles = [ [ [P.g, P.u] ] ],
                couplings = {(0,0,0):C.UVGC_189_21,(0,1,0):C.UVGC_169_1,(0,2,0):C.UVGC_169_1})

V_82 = CTVertex(name = 'V_82',
                type = 'UV',
                particles = [ P.c__tilde__, P.c ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1, L.FF3, L.FF5 ],
                loop_particles = [ [ [P.c, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_189_21,(0,1,0):C.UVGC_169_1,(0,2,0):C.UVGC_169_1})

V_83 = CTVertex(name = 'V_83',
                type = 'UV',
                particles = [ P.t__tilde__, P.t ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF2, L.FF3, L.FF4, L.FF5 ],
                loop_particles = [ [ [P.g, P.t] ] ],
                couplings = {(0,0,0):C.UVGC_232_83,(0,2,0):C.UVGC_232_83,(0,1,0):C.UVGC_229_80,(0,3,0):C.UVGC_229_80})

V_84 = CTVertex(name = 'V_84',
                type = 'UV',
                particles = [ P.d__tilde__, P.d ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1, L.FF3, L.FF5 ],
                loop_particles = [ [ [P.d, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_189_21,(0,1,0):C.UVGC_169_1,(0,2,0):C.UVGC_169_1})

V_85 = CTVertex(name = 'V_85',
                type = 'UV',
                particles = [ P.s__tilde__, P.s ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1, L.FF3, L.FF5 ],
                loop_particles = [ [ [P.g, P.s] ] ],
                couplings = {(0,0,0):C.UVGC_189_21,(0,1,0):C.UVGC_169_1,(0,2,0):C.UVGC_169_1})

V_86 = CTVertex(name = 'V_86',
                type = 'UV',
                particles = [ P.b__tilde__, P.b ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.FF1, L.FF3, L.FF5 ],
                loop_particles = [ [ [P.b, P.g] ] ],
                couplings = {(0,0,0):C.UVGC_189_21,(0,1,0):C.UVGC_169_1,(0,2,0):C.UVGC_169_1})

V_87 = CTVertex(name = 'V_87',
                type = 'UV',
                particles = [ P.g, P.g ],
                color = [ 'Identity(1,2)' ],
                lorentz = [ L.VV1, L.VV3 ],
                loop_particles = [ [ [P.g] ], [ [P.ghG] ], [ [P.t] ] ],
                couplings = {(0,0,0):C.UVGC_216_44,(0,0,1):C.UVGC_216_45,(0,0,2):C.UVGC_216_46,(0,1,2):C.UVGC_215_43})

