import React from 'react';
import { Target, Heart, Shield, Lightbulb, TrendingUp, Users, CheckCircle, Award } from 'lucide-react';
import { Card, CardContent } from './ui/card';
import { aboutData } from '../mock';

export const About = () => {
  const valueIcons = {
    Quality: CheckCircle,
    Safety: Shield,
    Integrity: Heart,
    Innovation: Lightbulb
  };

  return (
    <section id="about" className="py-24 bg-gradient-to-b from-white to-gray-50">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="max-w-3xl mx-auto text-center mb-16">
          <div className="inline-flex items-center gap-2 bg-amber-100 rounded-full px-4 py-2 mb-4">
            <Users className="w-4 h-4 text-amber-600" />
            <span className="text-amber-800 text-sm font-semibold">About Us</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            {aboutData.title}
          </h2>
          <p className="text-lg text-gray-600 leading-relaxed">
            {aboutData.description}
          </p>
        </div>

        {/* Mission Statement */}
        <div className="max-w-4xl mx-auto mb-20">
          <Card className="bg-gradient-to-br from-amber-600 to-amber-700 border-none shadow-2xl overflow-hidden">
            <CardContent className="p-8 md:p-12">
              <div className="flex items-start gap-4">
                <div className="bg-white/20 backdrop-blur-sm p-4 rounded-xl">
                  <Target className="w-8 h-8 text-white" />
                </div>
                <div>
                  <h3 className="text-2xl font-bold text-white mb-3">Our Mission</h3>
                  <p className="text-lg text-amber-50 leading-relaxed">
                    {aboutData.mission}
                  </p>
                </div>
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Core Values */}
        <div className="mb-20">
          <h3 className="text-3xl font-bold text-gray-900 text-center mb-12">Our Core Values</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {aboutData.values.map((value, index) => {
              const IconComponent = valueIcons[value.title];
              return (
                <Card
                  key={index}
                  className="group hover:shadow-xl transition-all duration-300 hover:-translate-y-2 border-2 border-gray-100 hover:border-amber-200"
                >
                  <CardContent className="p-6">
                    <div className="bg-amber-100 w-14 h-14 rounded-xl flex items-center justify-center mb-4 group-hover:bg-amber-600 transition-colors duration-300">
                      <IconComponent className="w-7 h-7 text-amber-600 group-hover:text-white transition-colors duration-300" />
                    </div>
                    <h4 className="text-xl font-bold text-gray-900 mb-2">{value.title}</h4>
                    <p className="text-gray-600">{value.description}</p>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>

        {/* Statistics */}
        <div className="bg-gradient-to-r from-slate-800 to-slate-900 rounded-3xl p-8 md:p-12 shadow-2xl">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-8">
            {aboutData.stats.map((stat, index) => (
              <div key={index} className="text-center">
                <div className="flex items-center justify-center mb-3">
                  {index === 0 && <Award className="w-6 h-6 text-amber-400 mr-2" />}
                  {index === 1 && <TrendingUp className="w-6 h-6 text-amber-400 mr-2" />}
                  {index === 2 && <CheckCircle className="w-6 h-6 text-amber-400 mr-2" />}
                  {index === 3 && <Users className="w-6 h-6 text-amber-400 mr-2" />}
                  <p className="text-4xl md:text-5xl font-bold text-white">{stat.number}</p>
                </div>
                <p className="text-amber-100 font-medium">{stat.label}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};